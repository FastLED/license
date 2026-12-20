import PermissionCases
open Lean Spike.Permission

def main (args : List String) : IO Unit := do
  match args with
  | ["export"] => IO.println (toJson policy).compress
  | ["check"] =>
    let input ← IO.ofExcept (Json.parse (← (← IO.getStdin).getLine))
    let recovered : Policy ← IO.ofExcept (fromJson? input)
    unless toJson recovered == input && recovered == policy do
      throw (IO.userError "recovered rule mismatch")
    IO.println (toJson (matrix recovered)).compress
  | _ => throw (IO.userError "expected export or check")
