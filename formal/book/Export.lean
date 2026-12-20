import Rules
open Lean Book

def main (args : List String) : IO Unit := do
  match args with
  | ["export"] => IO.println (toJson (encode rc3)).compress
  | ["check"] =>
    let raw := (← (← IO.getStdin).readToEnd).trimAscii.toString
    let _ ← IO.ofExcept (checkInput raw)
    IO.println "ok"
  | _ => throw (IO.userError "expected export or check")
