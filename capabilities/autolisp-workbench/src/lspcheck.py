"""Read AutoLISP as data. Print source-located diagnostics, never evaluate code."""
import argparse
from dataclasses import dataclass
import json
import re
from pathlib import Path
import sys


@dataclass
class Node:
    value: object
    line: int
    col: int


class ReaderError(ValueError):
    def __init__(self, message, line, col):
        super().__init__(message)
        self.line, self.col = line, col


def tokens(source):
    i, line, col = 0, 1, 1
    while i < len(source):
        start, row, column = i, line, col
        c = source[i]
        if source.startswith(";|", i):
            end = source.find("|;", i + 2)
            if end < 0:
                raise ReaderError("unterminated block comment", row, column)
            i = end + 2
        elif c == ";":
            end = source.find("\n", i)
            i = len(source) if end < 0 else end
        elif c.isspace():
            i += 1
        elif c in "()'":
            i += 1
            yield Node(c, row, column)
        elif c == '"':
            i += 1
            while i < len(source) and source[i] != '"':
                i += 2 if source[i] == "\\" else 1
            if i >= len(source):
                raise ReaderError("unterminated string", row, column)
            i += 1
            yield Node(source[start:i], row, column)
        else:
            while i < len(source) and not (source[i].isspace() or source[i] in "()';\""):
                i += 1
            yield Node(source[start:i].lower(), row, column)
        piece = source[start:i]
        breaks = piece.count("\n")
        line += breaks
        col = len(piece.rsplit("\n", 1)[-1]) + 1 if breaks else col + len(piece)


def forms(source):
    stream = iter(tokens(source))

    def parse(token, depth):
        if depth > 300:
            raise ReaderError("nesting exceeds verifier limit (300)", token.line, token.col)
        if token.value == ")":
            raise ReaderError("unexpected closing parenthesis", token.line, token.col)
        if token.value == "'":
            item = next(stream, None)
            if item is None:
                raise ReaderError("quote without an expression", token.line, token.col)
            return Node([Node("quote", token.line, token.col), parse(item, depth + 1)], token.line, token.col)
        if token.value != "(":
            if token.value == ".":
                raise ReaderError("misplaced dot", token.line, token.col)
            return token
        items = []
        for item in stream:
            if item.value == ")":
                return Node(items, token.line, token.col)
            if item.value == ".":
                tail = next(stream, None)
                if not items or tail is None or tail.value == ")":
                    raise ReaderError("missing dotted-pair member", item.line, item.col)
                items.extend([item, parse(tail, depth + 1)])
                closing = next(stream, None)
                if closing is None or closing.value != ")":
                    raise ReaderError("dotted pair must have one tail", item.line, item.col)
                return Node(items, token.line, token.col)
            items.append(parse(item, depth + 1))
        raise ReaderError("unclosed list", token.line, token.col)

    return [parse(token, 0) for token in stream]


def symbol(node):
    return node.value if isinstance(node.value, str) else None


def bindable(value):
    return (isinstance(value, str) and value not in {"t", "nil", ".", "/"}
            and not value.startswith('"')
            and not re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?", value))


BUILTINS = {"car": (1,1), "cdr": (1,1), "cons": (2,2), "assoc": (2,2),
            "entget": (1,2), "entmod": (1,1), "entupd": (1,1),
            "getvar": (1,1), "setvar": (2,2), "trans": (3,4),
            "vl-catch-all-apply": (2,2), "numberp": (1,1)}


def check(paths, local_prefixes=()):
    """Check direct calls. Optional prefixes identify helpers supplied by this build."""
    if not isinstance(local_prefixes, (list, tuple)) or any(
        not isinstance(prefix, str) or not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]*:", prefix)
        for prefix in local_prefixes
    ):
        raise ValueError("local_prefixes must be a list of namespace prefixes such as aw:")
    prefixes = tuple(prefix.lower() for prefix in local_prefixes)
    findings, definitions, calls = [], {}, []

    def note(path, node, code, message, severity="error"):
        findings.append(dict(file=str(path), line=node.line, column=node.col,
                             severity=severity, code=code, message=message))

    def visit(path, node, top=False):
        items = node.value
        if not isinstance(items, list) or not items:
            return
        name = symbol(items[0])
        args = items[1:]
        if name == "quote":
            return
        if top and name == "progn":
            for expr in args:
                visit(path, expr, top=True)
            return
        if name in ("defun", "defun-q", "lambda"):
            skip = 0 if name == "lambda" else 1
            fname = symbol(args[0]) if skip and args else None
            if (skip and not bindable(fname)) or len(args) <= skip or not isinstance(args[skip].value, list):
                note(path, node, "definition", "expected a function name and argument list" if skip else "expected argument list")
                return
            params = args[skip].value
            names = [symbol(n) for n in params]
            for idx, (n, var) in enumerate(zip(params, names)):
                if (var != "/" and not bindable(var)) or var in names[:idx]:
                    note(path, n, "binding", "invalid, protected or duplicate argument/local")
            arity = names.index("/") if "/" in names else len(names)
            if skip and top and fname:
                if fname in definitions:
                    note(path, args[0], "duplicate", f"second top-level definition of {fname}", "warning")
                definitions[fname] = arity
                if fname in ("t", "nil"):
                    note(path, args[0], "binding", "protected function name")
            for body in args[skip + 1:]:
                visit(path, body)
            return
        if name == "cond":
            for clause in args:
                if isinstance(clause.value, list):
                    for expr in clause.value:
                        visit(path, expr)
            return
        if name == "setq":
            if len(args) % 2:
                note(path, node, "setq-pairs", "setq requires variable/value pairs")
            for variable in args[::2]:
                if not bindable(symbol(variable)):
                    note(path, variable, "binding", "invalid assignment target")
        if name in ("tan", "acos", "fboundp", "consp", "stringp"):
            calls.append((path, node, name, len(args), True))
        elif name:
            calls.append((path, node, name, len(args), False))
        for expr in items if name is None else args:
            visit(path, expr)

    for path in paths:
        try:
            for node in forms(path.read_text(encoding="utf-8-sig")):
                visit(path, node, top=True)
        except ReaderError as exc:
            note(path, Node(None, exc.line, exc.col), "reader", str(exc))
        except (OSError, UnicodeError) as exc:
            note(path, Node(None, 1, 1), "input", str(exc))
    for path, node, name, arity, dialect in calls:
        if name in definitions and definitions[name] != arity:
            note(path, node, "arity", f"{name} expects {definitions[name]} argument(s), got {arity}")
        elif name not in definitions and name in BUILTINS:
            low, high = BUILTINS[name]
            if not low <= arity <= high:
                note(path, node, "arity", f"{name} accepts {low}..{high} argument(s), got {arity}")
        elif dialect and name not in definitions:
            note(path, node, "dialect", f"check availability or supply a definition for {name}", "warning")
        elif name not in definitions and name.startswith(prefixes):
            note(path, node, "undefined-local", f"no definition in these sources for {name}")
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="also fail on warnings")
    parser.add_argument("--local-prefix", action="append", default=[], metavar="NAME:",
                        help="require direct calls with this prefix to resolve within the sources")
    args = parser.parse_args()
    paths = []
    for path in args.paths:
        if path.is_dir():
            matches = sorted(p for p in path.rglob("*") if p.is_file() and p.suffix.lower() == ".lsp")
            if not matches:
                parser.error(f"no LISP sources in {path}")
            paths.extend(matches)
        else:
            paths.append(path)
    try:
        results = check(list(dict.fromkeys(p.resolve() for p in paths)), args.local_prefix)
    except ValueError as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print("{file}:{line}:{column} {severity} {code} {message}".format(**r))
        print(f"{len(results)} finding(s)")
    return int(any(r["severity"] == "error" or args.strict for r in results))


if __name__ == "__main__":
    sys.exit(main())
