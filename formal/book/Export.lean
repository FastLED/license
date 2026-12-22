import Rules
open Lean Book

def main (args : List String) : IO Unit := do
  match args with
  | ["export"] => IO.println (toJson (encode rc3)).compress
  | ["check"] =>
    let raw := (← (← IO.getStdin).readToEnd).trimAscii.toString
    let _ ← IO.ofExcept (checkInput raw)
    IO.println "ok"
  | ["check-valid"] =>
    let raw := (← (← IO.getStdin).readToEnd).trimAscii.toString
    let _ ← IO.ofExcept (checkValidInput raw)
    IO.println "ok"
  | ["check-batch"] =>
    let raw := (← (← IO.getStdin).readToEnd).trimAscii.toString
    for line in raw.splitOn "\n" do
      if line.isEmpty then continue
      match checkInput line with
      | .ok _ => IO.println "ok"
      | .error msg => IO.println s!"err:{msg}"
  | _ => throw (IO.userError "expected export, check, or check-batch")
