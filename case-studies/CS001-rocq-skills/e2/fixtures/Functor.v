Module Type S.
  Parameter p : True.
End S.
Module F (X : S).
  Definition x := X.p.
End F.
Theorem t : True.
Proof. exact I. Qed.
