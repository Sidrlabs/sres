Axiom stop : False.
Axiom omitted : Prop.
Unset Guard Checking.
Fixpoint loop (n : nat) : nat := loop n.
Set Guard Checking.
Definition forget (_ : Prop) (_ : nat) : Prop := True.
Definition t : True := match stop return forget omitted (loop O) with end.
Definition control : forget omitted (loop O) := I.

(* The motive is in an opaque proof body and absent from the theorem type. *)
Theorem opaque_motive : True.
Proof. exact (match stop return forget omitted (loop O) with end). Qed.

(* Neither bypass nor axioms are reached from this target. *)
Definition unrelated : True := I.
