;;; Read native dynamic property values on one Windows AutoCAD reference.
(defun gl:read (ent / obj props prop value)
  (setq obj (vlax-ename->vla-object ent))
  (cond
    ((/= "AcDbBlockReference" (vla-get-ObjectName obj)) (princ "\nPick an INSERT."))
    ((/= :vlax-true (vla-get-IsDynamicBlock obj)) (princ "\nStatic reference."))
    (T
      (princ "\nEffective name: ") (princ (vla-get-EffectiveName obj))
      (setq props (vlax-invoke obj 'GetDynamicBlockProperties))
      (foreach prop props
        (setq value (vlax-get-property prop 'Value))
        (if (eq (type value) 'VARIANT) (setq value (vlax-variant-value value)))
        (princ "\n") (prin1 (list (vla-get-PropertyName prop) value
                            (if (= :vlax-true (vla-get-ReadOnly prop)) 'locked 'writable)))))))
(defun c:GRIPREAD (/ pick result)
  (vl-load-com)
  (if (setq pick (entsel "\nSelect a block reference: "))
    (progn (setq result (vl-catch-all-apply 'gl:read (list (car pick))))
           (if (vl-catch-all-error-p result) (princ (vl-catch-all-error-message result)))))
  (princ))

;;; Run on the LINE obtained by exploding a COPY of a test instance.
(defun c:GLWITNESS (/ pick data field pt)
  (if (and (setq pick (entsel "\nSelect an exploded test LINE: "))
           (setq data (entget (car pick))) (= (cdr (assoc 0 data)) "LINE"))
    (foreach field '(10 11)
      (setq pt (cdr (assoc field data)))
      (princ "\n") (princ (if (= field 10) "start " "end "))
      (princ (strcat "[" (rtos (car pt) 2 12) ", " (rtos (cadr pt) 2 12) "]"))))
  (princ))
(princ)
