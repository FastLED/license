import Lean.Data.Json

/- Issue 33. Interpret only the protocol's typed domains. In particular,
   "silent" is local to the selected query, never a blanket permission. -/
namespace Policy

inductive Verdict where
  | silent | permit | due | satisfied | violated | forbid | conflict
  | review | cured | terminated | unreachableCase | live
  deriving DecidableEq, Repr
open Verdict

def encode : Verdict → Int
  | silent => 0
  | permit => 1
  | due => 2
  | satisfied => 3
  | violated => 4
  | forbid => 5
  | conflict => 6
  | review => 7
  | cured => 8
  | terminated => 9
  | unreachableCase => 10
  | live => 11

def duty (active : Bool) := if active then due else silent

def deadline (active done : Bool) :=
  if active then (if done then satisfied else violated) else silent

-- P1–P4
def permission (action : Int) :=
  if 1 ≤ action ∧ action ≤ 4 then permit else silent

def source (distributed commercial modified : Bool) :=
  distributed && commercial && modified

-- E1: a known override makes unknown education immaterial.
def school (trigger : Bool) (education : Int) (product : Bool) :=
  if !trigger then silent else if product then due else
  if education = -1 then review else duty (education == 0)

-- T1 uses the first source for this version only. T2 is the synthetic clock.
def inTime (dist first : Int) := decide (0 ≤ first ∧ first ≤ dist)

def remedy (repeated : Bool) (notice compliance : Int) (written : Bool) :=
  if repeated then (if written then cured else terminated)
  else if notice < 0 then violated
  else if notice ≤ compliance ∧ compliance ≤ notice + 2592000 then cured
  else terminated

-- C1/C2 and C3/C4 each constrain a single Boolean decision.
-- x means publish, restored at day 31, or distributed, respectively.
def feasible (yes no x : Bool) := (!yes || x) && (!no || !x)

def consistency (yes no : Bool) (failure : Verdict) :=
  if feasible yes no true || feasible yes no false then live else failure

def publication (required banned : Bool) := consistency required banned conflict
def restoration (permanent automatic : Bool) := consistency automatic permanent conflict
def exceptionScope (privateOnly needsDist : Bool) :=
  consistency needsDist privateOnly unreachableCase

-- A1–A3
def agent (approval : Int) (secret sensitive : Bool) :=
  if secret || sensitive then forbid else
  if approval = -1 then review else if approval = 1 then permit else forbid

def survivesElection (elected incompatible : Bool) := !(elected && incompatible)

-- RC3 §§2.7,5.1 do not expressly resolve all-rights termination vs scope.
def patent (omitted : Bool) := if omitted then review else silent

-- §11.1 includes retired tools. Retirement alone does not decide materiality.
def internalTool (modified : Bool) (material : Int) (paid _retired : Bool) :=
  if modified && paid then
    (if material = -1 then review else duty (material == 1))
  else silent

-- §§1.10(b),11.2
def sketch (includeOnly copied : Bool) :=
  if copied then due else if includeOnly then review else silent

-- H1, hypothetical
def disclosure (embargo : Bool) (lift release : Int) :=
  if !embargo then deadline true (release == 0)
  else if release < 0 then (if lift < 0 then due else violated)
  else if lift < 0 ∨ release < lift then forbid
  else deadline true (decide (release ≤ lift + 86400))

def query (q : Nat) (a b c d e : Int) : Verdict :=
  match q with
  | 1 => permission a
  | 2 => deadline (a == 1) (b == 1)
  | 3 => deadline (source (a == 1) (b == 1) (c == 1)) (d == 1)
  | 4 => duty (source (a == 1) (b == 1) (c == 1))
  | 5 => duty (a == 1)
  | 6 => school (source (a == 1) (b == 1) (c == 1)) d (e == 1)
  | 7 => deadline true (inTime b (if a = 1 then c else d))
  | 8 => remedy (a == 1) b c (d == 1)
  | 9 => publication (a == 1) (b == 1)
  | 10 => restoration (a == 1) (b == 1)
  | 11 => exceptionScope (a == 1) (b == 1)
  | 12 => if a = 1 then agent b (c == 1) (d == 1) else duty (e == 1)
  | 13 => deadline true (if c = 1 then b == 1 else d == 1)
  | 14 => duty ((a != 1 || b == 1) && survivesElection (c == 1) (d == 1))
  -- L7, in coverage.md order
  | 15 => deadline (a == 1) (b == 1)
  | 16 => if a = 1 ∧ b = 0 then forbid else silent
  | 17 => if a = 1 ∧ b = 1 then terminated else silent
  | 18 => deadline (a == 1 && b == 1) (c == 1)
  | 19 => deadline (a == 1 && b == 1) (c == 1 || d == 1)
  | 20 => deadline (a == 1 && b == 1) (c == 1)
  | 21 => deadline (a == 1 && b == 1) (c == 1)
  -- L8, RC3 only. "timely" is supplied, including local calendar handling.
  | 22 => patent (a == 1)
  | 23 => internalTool (a == 1) b (c == 1) (d == 1)
  | 24 => sketch (a == 1) (b == 1)
  | 25 => deadline (a == 1 && b == 1) (c == 1 && d == 1 && e == 1)
  | 26 => duty (!(a == 1 && b == 1 && c == 1))
  | 27 => deadline (a == 1) (b == 1)
  | 28 => if a = 1 then permit else forbid
  | 29 => silent
  | 30 => disclosure (a == 1) b c
  | _ => review

-- Exhaustive pilot. Test both existence and deadline through the dispatcher,
-- with an independent specification by cases over all four Boolean facts.
def bit (b : Bool) : Int := if b then 1 else 0

theorem pilot (dist commercial modified met : Bool) :
    let d := bit dist
    let c := bit commercial
    let m := bit modified
    let t := bit met
    (query 2 d t 0 0 0 = if dist then (if met then satisfied else violated) else silent) ∧
    (query 5 d 0 0 0 0 = if dist then due else silent) ∧
    (query 3 d c m t 0 = if !dist || !commercial || !modified then silent
                          else if met then satisfied else violated) ∧
    (query 4 d c m 0 0 = if !dist || !commercial || !modified then silent else due) := by
  cases dist <;> cases commercial <;> cases modified <;> cases met <;> decide

theorem pilotActions :
    [1,2,3,4,5].map (fun a => query 1 a 0 0 0 0) =
      [permit, permit, permit, permit, silent] := by decide

theorem nonvacuous :
    query 1 4 0 0 0 0 = permit ∧ query 2 1 0 0 0 0 = violated ∧
    query 3 1 1 1 0 0 = violated ∧ query 3 1 1 1 1 0 = satisfied ∧
    query 4 1 1 1 0 0 = due ∧ query 4 0 1 1 0 0 = silent := by decide

theorem educationUnknown (d c m p : Bool) :
    (query 6 (bit d) (bit c) (bit m) (-1) (bit p) = review) ↔
    (d ∧ c ∧ m ∧ ¬p) := by
  cases d <;> cases c <;> cases m <;> cases p <;> decide

theorem sameVersion (d s other : Int) :
    query 7 1 d s other 0 = satisfied ↔ 0 ≤ s ∧ s ≤ d := by
  simp [query, deadline, inTime]

theorem versionTwo (d s other : Int) :
    query 7 2 d other s 0 = satisfied ↔ 0 ≤ s ∧ s ≤ d := by
  simp [query, deadline, inTime]

theorem firstWindow (n c w : Int) (h : 0 ≤ n) :
    query 8 0 n c w 0 = cured ↔ n ≤ c ∧ c ≤ n + 2592000 := by
  simp [query, remedy, Int.not_lt.mpr h]

theorem repeatWritten (n c w : Int) :
    query 8 1 n c w 0 = cured ↔ w = 1 := by
  simp [query, remedy]

-- C1/C2: must publish and must refrain. C3/C4: must be both restored
-- and still terminated. C5/C6: must distribute and remain private.
theorem noDecision (x : Bool) : feasible true true x = false := by
  cases x <;> decide

theorem fixedDecisions :
    feasible true false true ∧ feasible false true false ∧
    feasible false false true := by decide

theorem allPairs (a b : Bool) :
    publication a b = (if a && b then conflict else live) ∧
    restoration a b = (if a && b then conflict else live) ∧
    exceptionScope a b = (if a && b then unreachableCase else live) := by
  cases a <;> cases b <;> decide

theorem separateRoles (approval secret sensitive : Int) :
    query 12 2 approval secret sensitive 1 = due := by rfl

theorem retired (m substantial paid : Int) :
    query 23 m substantial paid 0 0 = query 23 m substantial paid 1 0 := by rfl

theorem unclearApproval : query 28 (-1) 0 0 0 0 = forbid := by decide

theorem disclosureSurvival (r s a : Int) :
    query 13 r s 1 a 0 = satisfied ↔ s = 1 := by
  simp [query, deadline]

theorem materialUnknown (m paid retiredFlag : Bool) :
    query 23 (bit m) (-1) (bit paid) (bit retiredFlag) 0 = review ↔ m ∧ paid := by
  cases m <;> cases paid <;> cases retiredFlag <;> decide

theorem election (eligible elected incompatible : Bool) :
    query 26 (bit eligible) (bit elected) (bit incompatible) 0 0 = silent ↔
      eligible ∧ elected ∧ incompatible := by
  cases eligible <;> cases elected <;> cases incompatible <;> decide

theorem unembargoed (l p : Int) :
    query 30 0 l p 0 0 = (if p = 0 then satisfied else violated) := by
  simp [query, disclosure, deadline]

theorem embargoActive (p : Int) :
    query 30 1 (-1) p 0 0 = (if p < 0 then due else forbid) := by
  simp [query, disclosure]

theorem embargoLifted (l p : Int) (h : 0 ≤ l) :
    query 30 1 l p 0 0 =
      (if l ≤ p ∧ p ≤ l + 86400 then satisfied
       else if 0 ≤ p ∧ p < l then forbid else violated) := by
  simp [query, disclosure, deadline, Int.not_lt.mpr h]
  repeat' split
  all_goals first | rfl | omega

def evaluate : List Int → Except String Int
  | [q,a,b,c,d,e,_,_] =>
    if 1 ≤ q ∧ q ≤ 30 then pure (encode (query q.toNat a b c d e))
    else .error "outside Q1–30"
  | _ => .error "expected eight integers"

end Policy

open Lean

def batch (input : String) : Except String Json := do
  let rows : List (List Int) ← fromJson? (← Json.parse input)
  return toJson (← rows.mapM Policy.evaluate)

def main : IO Unit := do
  match batch (← (← IO.getStdin).readToEnd) with
  | .ok result => IO.println result.compress
  | .error e => throw (IO.userError e)
