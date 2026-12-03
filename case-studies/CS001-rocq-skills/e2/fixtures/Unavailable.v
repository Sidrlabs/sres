Module Type S.
  Parameter p : True.
End S.
Declare Module Undetermined : S.
Axiom w : True.
Definition t : True := let _ := w in Undetermined.p.
