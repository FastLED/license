import Reciprocity

namespace Spike
open RC3

inductive Choice where
  | earliest | latest
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

inductive Boundary where
  | inclusive | strict
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

-- Only the two deadline slots vary within the §11.3(a) production.
structure Rule where
  choice : Choice
  boundary : Boundary
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

def base : Rule := ⟨.earliest, .inclusive⟩
def variants := [base, ⟨.earliest, .strict⟩, ⟨.latest, .inclusive⟩, ⟨.latest, .strict⟩]

theorem exhaustive (r : Rule) : r ∈ variants := by
  rcases r with ⟨c,b⟩
  cases c <;> cases b <;> decide

def lastDay (v : Nat) (unknown : Bool) : List Event → Option Nat
  | [] => none
  | e :: rest =>
    let later := lastDay v unknown rest
    if e.version == v && (trigger e).getD unknown then
      some (max e.day (later.getD e.day))
    else later

-- Most permissive and most restrictive deadlines across uncertain events.
def dates (choice : Choice) (r : Release) : Option Nat × Option Nat :=
  let possible := firstDay r.version true r.events
  match choice with
  | .earliest => (firstDay r.version false r.events, possible)
  | .latest =>
    match lastDay r.version false r.events with
    | none => (none, possible) -- just the first uncertain event might qualify
    | some d => (lastDay r.version true r.events, some d)

def check (b : Boundary) (r : Release) (due : Option Nat) : Verdict :=
  match due with
  | none => .clear
  | some d =>
    let matchesDay := match b with
      | .inclusive => timely r.version d r.upstreamUsable
      | .strict => fun p =>
        p.version == r.version && qualifies r.upstreamUsable p && decide (p.day < d)
    if r.reports.any matchesDay then .clear else .violation

def evaluate (rule : Rule) (r : Release) : Verdict :=
  let (best, worst) := dates rule.choice r
  match r.work with
  | .unchanged | .independent => .clear
  | .ambiguous => .review
  | .modified =>
    if check rule.boundary r best = .violation then .violation
    else if check rule.boundary r worst = .violation then .review else .clear

theorem agrees (r : Release) : evaluate base r = RC3.assess r := by
  unfold evaluate base dates RC3.assess RC3.assessOn
  cases firstDay r.version false r.events <;>
    cases firstDay r.version true r.events <;> cases r.work <;> rfl

#print axioms agrees
#print axioms exhaustive
end Spike
