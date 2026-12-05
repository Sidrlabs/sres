Unset Positivity Checking.
Inductive bad : Prop := make_bad : (bad -> False) -> bad.
Set Positivity Checking.
Definition t := bad.
