;;; Windows ActiveX. A read-only demonstration of document-qualified access.
(defun aw:text-by-handle (doc handle / object)
  (setq object (vla-HandleToObject doc handle))
  (if (vlax-property-available-p object 'TextString)
    (vla-get-TextString object)
    nil))
(defun c:AWDOCPROBE (/ docs name handle answer)
  (vl-load-com)
  (setq docs (vla-get-Documents (vlax-get-acad-object)))
  (setq name (getstring T "\nExact name of an open drawing, including extension: ")
        handle (getstring "\nObject handle from that drawing: "))
  (if (and (/= name "") (/= handle ""))
    (progn
      (setq answer (vl-catch-all-apply
        '(lambda () (aw:text-by-handle (vla-Item docs name) handle)) nil))
      (if (vl-catch-all-error-p answer) (princ (vl-catch-all-error-message answer))
        (progn (princ "\nTextString: ") (prin1 answer)))))
  (princ))
(princ)
