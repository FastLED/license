import Cases
open Lean Spike

def main (args : List String) : IO Unit := do
  match args with
  | ["export"] => IO.println (toJson variants).compress
  | ["check"] =>
    let line ← (← IO.getStdin).getLine
    let input ← IO.ofExcept (Json.parse line)
    let recovered : List Rule ← IO.ofExcept (fromJson? input)
    unless toJson recovered == input && recovered == variants do
      throw (IO.userError "recovered rule mismatch")
    let rows := recovered.map fun rule =>
      Json.mkObj (casesToCheck.map fun (name, r) => (name, toJson (evaluate rule r)))
    IO.println (toJson rows).compress
  | _ => throw (IO.userError "expected export or check")
