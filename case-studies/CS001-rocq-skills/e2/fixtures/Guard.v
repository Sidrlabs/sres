Unset Guard Checking.
Fixpoint loop (n : nat) {struct n} : nat := loop n.
Set Guard Checking.
Definition t : nat := loop O.
