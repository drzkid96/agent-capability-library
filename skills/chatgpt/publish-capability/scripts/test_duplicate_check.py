import json, tempfile, unittest
from pathlib import Path
from duplicate_check import compare


def fixture(root, slug, content, version='1.0.0', docs='docs', filename='main.py'):
    d = root / slug
    (d / 'src').mkdir(parents=True, exist_ok=True)
    meta = dict(id=slug, title=slug, description='code', version=version, path=f'capabilities/{slug}', status='experimental', license='MIT', tags=[])
    (d/'release.json').write_text(json.dumps(meta)); (d/'README.md').write_text(docs)
    (d/'src'/filename).write_text(content)
    return d, meta


class Checks(unittest.TestCase):
    def test_cases(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); lib=root/'lib'; caps=lib/'capabilities'; caps.mkdir(parents=True)
            index=lib/'catalog.json'; index.write_text(json.dumps(dict(schema_version=1, capabilities=[])))
            stage=root/'stage'; s,_=fixture(stage,'alpha','print(1)')
            self.assertEqual(compare(s,lib)['action'],'NEW')
            old,entry=fixture(caps,'alpha','print(1)'); index.write_text(json.dumps(dict(schema_version=1,capabilities=[entry])))
            self.assertEqual(compare(s,lib)['action'],'SKIP')
            s,_=fixture(stage,'alpha','print(1)',version='2.0.0'); self.assertEqual(compare(s,lib)['action'],'SKIP')
            s,_=fixture(stage,'alpha','print(2)',version='2.0.0'); self.assertEqual(compare(s,lib)['action'],'UPDATE')
            s,_=fixture(stage,'beta','print(1)',filename='renamed.py'); self.assertEqual(compare(s,lib)['action'],'REUSE')
            (s/'src'/'extra.py').write_text('print(3)'); self.assertEqual(compare(s,lib)['action'],'REVIEW')
            (caps/'unindexed').mkdir(); self.assertRaises(ValueError,compare,s,lib)

    def test_docs_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); lib=root/'lib'; caps=lib/'capabilities'; caps.mkdir(parents=True)
            old,entry=fixture(caps,'alpha','pass'); (lib/'catalog.json').write_text(json.dumps(dict(schema_version=1,capabilities=[entry])))
            s,_=fixture(root/'stage','alpha','pass',docs='clearer explanation')
            result=compare(s,lib); self.assertEqual(result['action'],'UPDATE'); self.assertTrue(result['existing']['same_source'])

if __name__=='__main__': unittest.main()
