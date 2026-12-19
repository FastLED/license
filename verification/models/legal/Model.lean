import LegalLean.Defeasible
import Lean.Data.Json

open LegalLean

inductive Verdict where
  | silent | norm (n : Deontic) | satisfied | violated | conflict
  | review | cured | terminated | unreachable | live
  deriving DecidableEq

open Verdict

def code : Verdict → Nat
  | silent => 0
  | norm .permitted => 1
  | norm .obligatory => 2
  | satisfied => 3
  | violated => 4
  | norm .prohibited => 5
  | conflict => 6
  | review => 7
  | cured => 8
  | terminated => 9
  | unreachable => 10
  | live => 11

def duty (active : Bool) := if active then norm .obligatory else silent

def assess (position : Verdict) (done : Bool) : Verdict :=
  match position with
  | norm .obligatory => if done then satisfied else violated
  | v => v

-- Complete the uncertain fact both ways. Ask for review only on disagreement.
def resolve (x : Int) (f : Bool → Verdict) :=
  if x == -1 then if f true = f false then f true else review
  else f (x == 1)

structure Context where
  distributed : Bool
  commercial : Bool
  modified : Bool

def permission (action : Int) :=
  if 1 ≤ action ∧ action ≤ 4 then norm .permitted else silent

def notice : LegalRule Context where
  id := "P2"
  description := "Preserve the copyright notice"
  priority := ⟨0, "pilot"⟩
  modality := .obligatory
  applicable := fun x => x.distributed
  conclusion := fun x => x.distributed = true
  defeatedBy := []

def publication : LegalRule Context where
  id := "P3"
  description := "Publish modified source by distribution"
  priority := ⟨0, "pilot"⟩
  modality := .obligatory
  applicable := fun x => x.distributed && x.commercial && x.modified
  conclusion := fun x => x.distributed ∧ x.commercial ∧ x.modified
  defeatedBy := ["E1"]

def applyRule (rule : LegalRule Context) (x : Context) :=
  if rule.applicable x then norm rule.modality else silent

theorem p1 (a : Int) : permission a = norm .permitted ↔ 1 ≤ a ∧ a ≤ 4 := by
  simp [permission]

theorem p2 (x : Context) : applyRule notice x = norm .obligatory ↔ notice.conclusion x := by
  simp [applyRule, notice]

theorem p3 (x : Context) :
    applyRule publication x = norm .obligatory ↔ publication.conclusion x := by
  simp [applyRule, publication, and_assoc]

theorem p4 (x : Context) (h : x.distributed = false) :
    applyRule publication x = silent := by
  simp [applyRule, publication, h]

theorem atDeadline (rule : LegalRule Context) (x : Context)
    (h : applyRule rule x = norm .obligatory) :
    assess (applyRule rule x) true = satisfied ∧
    assess (applyRule rule x) false = violated := by
  rw [h]
  decide

theorem nonvacuous :
    ∃ x : Context, applyRule notice x = norm .obligatory ∧
      applyRule publication x = norm .obligatory :=
  ⟨⟨true, true, true⟩, by decide⟩

example : applyRule publication ⟨false, true, true⟩ = silent := by decide

def educationRule (x : Context) (education product : Bool) : Verdict :=
  if h : applyRule publication x = norm .obligatory then
    let claim : DefeasiblyHolds (publication.conclusion x) :=
      ⟨publication.id, ⟨"input facts", none, (p3 x).mp h⟩,
       publication.defeatedBy, education && !product⟩
    if claim.defeated then silent else norm publication.modality
  else silent

def cureRule (repeatOffense written : Bool) (noticeTime cure : Int) :=
  if repeatOffense then if written then cured else terminated
  else if noticeTime < 0 then violated
  else if noticeTime ≤ cure ∧ cure ≤ noticeTime + 2592000 then cured
  else terminated

-- C1/C2 choose whether to publish. C3/C4 choose whether rights remain
-- terminated at day 31. C5/C6 choose whether activity is private.
def compatible (positive negative choice : Bool) :=
  (!positive || choice) && (!negative || !choice)

def consistency (positive negative : Bool) (failure : Verdict) :=
  if compatible positive negative true || compatible positive negative false
  then live else failure

theorem impossible (choice : Bool) : compatible true true choice = false := by
  cases choice <;> decide

theorem controls :
    compatible true false true ∧ compatible false true false ∧
    compatible false false true ∧ compatible false false false := by decide

example : consistency true true conflict = conflict := by decide
example : consistency true true unreachable = unreachable := by decide
example : consistency true false conflict = live := by decide
example : consistency false true unreachable = live := by decide

def agent (approval : Int) (unsafeContent : Bool) :=
  if unsafeContent then norm .prohibited
  else resolve approval fun granted => norm (if granted then .permitted else .prohibited)

-- H1. A missing publication is never an early release.
def disclosure (embargo : Bool) (lifted published : Int) : Verdict :=
  if !embargo then assess (duty true) (published == 0)
  else if lifted < 0 then
    if published < 0 then duty true else norm .prohibited
  else if published < 0 then violated
  else if published < lifted then norm .prohibited
  else assess (duty true) (decide (published ≤ lifted + 86400))

def yes (x : Int) := x == 1

-- Inputs follow protocol.md. No text variant is selected by the scored interface.
def query (q a b c d e : Int) : Verdict :=
  let x : Context := ⟨yes a, yes b, yes c⟩
  match q with
  | 1 => permission a
  | 2 => assess (applyRule notice x) (yes b)
  | 3 => assess (applyRule publication x) (yes d)
  | 4 => applyRule publication x
  | 5 => applyRule notice x
  | 6 => resolve d fun edu => educationRule x edu (yes e)
  | 7 =>
    let source := if a == 1 then c else d
    assess (applyRule publication ⟨true, true, true⟩) (decide (0 ≤ source ∧ source ≤ b))
  | 8 => cureRule (yes a) (yes d) b c
  | 9 | 10 => consistency (yes a) (yes b) conflict
  | 11 => consistency (yes a) (yes b) unreachable
  | 12 => if a == 1 then agent b (yes c || yes d) else duty (yes e)
  | 13 => assess (duty true) (if yes c then yes b else yes d)
  | 14 => duty ((!yes a || yes b) && !(yes c && yes d))
  | 15 => assess (duty (yes a)) (yes b)
  | 16 => if yes a && !yes b then norm .prohibited else silent
  | 17 => if yes a && yes b then terminated else silent
  | 18 => assess (duty (yes a && yes b)) (yes c)
  | 19 => assess (duty (yes a && yes b)) (yes c || yes d)
  | 20 | 21 => assess (duty (yes a && yes b)) (yes c)
  | 22 => if yes a then review else silent
  | 23 => resolve b fun material => duty (yes a && material && yes c)
  | 24 => if yes b then duty true else if yes a then review else silent
  | 25 => assess (duty (yes a && yes b)) (yes c && yes d && yes e)
  | 26 => duty (!(yes a && yes b && yes c))
  | 27 => assess (duty (yes a)) (yes b)
  | 28 => norm (if yes a then .permitted else .prohibited)
  | 29 => silent
  | 30 => disclosure (yes a) b c
  | _ => review

def runRow : List Int → Except String Nat
  | [q,a,b,c,d,e,_,_] => if 1 ≤ q ∧ q ≤ 30 then .ok (code (query q a b c d e))
                            else .error "unsupported query"
  | _ => .error "expected eight integers"

def runBatch (input : String) : Except String String := do
  let rows : List (List Int) ← Lean.fromJson? (← Lean.Json.parse input)
  return (Lean.toJson (← rows.mapM runRow)).compress

def main : IO Unit := do
  match runBatch (← (← IO.getStdin).readToEnd) with
  | .ok output => IO.println output
  | .error message => throw (IO.userError message)
