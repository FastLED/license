import Notice
import Reciprocity

open RC3 Lean

def verdict (v : Verdict) : Json × UInt32 :=
  (Json.mkObj [("verdict", toJson v)], match v with
    | .clear => 0
    | .violation => 1
    | .review => 3)

def runQuery : Query → Json × UInt32
  | .release r => verdict (assess r)
  | .distribution v day one two =>
    -- Q7 from the pilot only. null means no publication.
    verdict (if (if v == 1 then one else two).any (· ≤ day) then .clear else .violation)
  | .publish auth secret ready =>
    let advice := advise auth secret ready
    (Json.mkObj [("advice", toJson advice)], if advice == .eligible then 0 else 3)

def main : IO UInt32 := do
  let input ← (← IO.getStdin).readToEnd
  match Json.parse input >>= decode with
  | .error reason =>
    IO.println (Json.mkObj [("error", toJson reason)]).compress
    return 2
  | .ok query =>
    let (answer, status) := runQuery query
    IO.println answer.compress
    return status
