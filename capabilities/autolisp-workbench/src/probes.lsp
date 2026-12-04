;;; Inspect the entity before editing. Reports selected DXF fields in record order.
(defun c:AWINSPECT (/ pick field)
  (if (setq pick (entsel "\nPick an entity to inspect: "))
    (foreach field (entget (car pick))
      (if (member (car field) '(0 2 5 8 10 11 40 41 45 50 71 72 73 90 172 210 304 343))
        (progn (princ "\n") (prin1 field)))))
  (princ))

;;; MTEXT has a WCS insertion point and WCS X-direction vector.
(defun c:AWMASKSAMPLE (/ a b vec origin)
  (if (and (setq a (getpoint "\nInsertion: "))
           (setq b (getpoint a "\nBaseline direction: "))
           (> (distance a b) 1e-9))
    (progn
      (setq origin (trans a 1 0) vec (trans (mapcar '- b a) 1 0 T))
      (if (or (> (abs (caddr vec)) 1e-8)
              (> (abs (- (abs (caddr (trans '(0 0 1) 1 0 T))) 1.0)) 1e-8))
        (princ "\nUse a plan UCS and a horizontal baseline.")
        (if (entmake (list '(0 . "MTEXT") '(100 . "AcDbEntity")
                       (cons 8 (getvar "CLAYER")) '(100 . "AcDbMText")
                       (cons 10 origin) '(40 . 1.0) '(41 . 12.0) '(71 . 1)
                       '(1 . "Mask sample") (cons 11 (mapcar '(lambda (x) (/ x (distance a b))) vec))
                       '(210 0.0 0.0 1.0) '(90 . 3) '(63 . 7) '(45 . 1.25)))
          (princ "\nCreated MTEXT. Inspect its anchor, direction and mask at plot scale.")
          (princ "\nMTEXT creation failed.")))))
  (princ))

;;; ActiveX for Windows. Read through the selected object's document ownership.
(defun aw:box (obj / low high result)
  (setq result (vl-catch-all-apply 'vla-GetBoundingBox (list obj 'low 'high)))
  (if (vl-catch-all-error-p result) nil
    (list (vlax-safearray->list low) (vlax-safearray->list high))))
(defun c:AWBOUNDS (/ pick obj box)
  (vl-load-com)
  (if (setq pick (entsel "\nPick an object for WCS bounds: "))
    (progn (setq obj (vlax-ename->vla-object (car pick)) box (aw:box obj))
           (if box (prin1 box) (princ "\nNo usable bounds returned."))))
  (princ))
(princ)
