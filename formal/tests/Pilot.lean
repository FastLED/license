import Lean.Data.Json

-- Standalone 32-history pilot regression check decoupled from the archived
-- 10-language bakeoff (git tag archive/language-bakeoff-2026).
namespace PilotCheck

inductive Verdict where
  | silent | due | satisfied | violated
  deriving DecidableEq, Repr

def encode : Verdict → Int
  | .silent => 0
  | .due => 2
  | .satisfied => 3
  | .violated => 4

def duty (active : Bool) : Verdict := if active then .due else .silent

def deadline (active done : Bool) : Verdict :=
  if active then (if done then .satisfied else .violated) else .silent

def source (distributed commercial modified : Bool) : Bool :=
  distributed && commercial && modified

def query (q : Nat) (a b c d : Int) : Verdict :=
  match q with
  | 2 => deadline (a == 1) (b == 1)
  | 3 => deadline (source (a == 1) (b == 1) (c == 1)) (d == 1)
  | 4 => duty (source (a == 1) (b == 1) (c == 1))
  | 5 => duty (a == 1)
  | _ => .silent

theorem noticeDutyMatches (d : Bool) :
    encode (query 5 (if d then 1 else 0) 0 0 0) = (if d then 2 else 0) := by
  cases d <;> rfl

theorem sourceDeadlineMatches (d c m t : Bool) :
    encode (query 3 (if d then 1 else 0) (if c then 1 else 0)
      (if m then 1 else 0) (if t then 1 else 0)) =
      if d && c && m then (if t then 3 else 4) else 0 := by
  cases d <;> cases c <;> cases m <;> cases t <;> rfl

end PilotCheck

def main : IO Unit := do
  let raw ← (← IO.getStdin).readToEnd
  let json ← IO.ofExcept (Lean.Json.parse raw)
  let rows : List (List Int) ← IO.ofExcept (Lean.fromJson? json)
  let out := rows.map fun row =>
    match row with
    | q :: a :: b :: c :: d :: _ => PilotCheck.encode (PilotCheck.query q.toNat a b c d)
    | _ => 0
  IO.println (Lean.toJson out).compress
