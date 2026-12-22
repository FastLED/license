import Reciprocity

-- Deadline and separate-permission policy models consolidated from the former
-- two-clause pilot, preserving every theorem and distinguishing example proof.
namespace Book.Policy
open RC3

inductive Choice where
  | earliest | latest
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

inductive Boundary where
  | inclusive | strict
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

structure Rule where
  choice : Choice
  boundary : Boundary
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

def base : Rule := ⟨.earliest, .inclusive⟩
def variants := [base, ⟨.earliest, .strict⟩, ⟨.latest, .inclusive⟩, ⟨.latest, .strict⟩]

theorem exhaustive (r : Rule) : r ∈ variants := by
  rcases r with ⟨c, b⟩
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
    | none => (none, possible)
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

-- Distinguishing deadline test cases.
private def pFork (v d : Nat) : Disclosure := ⟨v, d, .fork, true, true, true, true, false⟩
private def pSale (d : Nat) : Event := ⟨7, d, .sale, none, false⟩

private def casesToCheck : List (String × Release) := [
  ("private", {version := 7, work := .modified}),
  ("undisclosed", commercial 7 20 []),
  ("sameDay", commercial 7 20 [pFork 7 20]),
  ("late", commercial 7 20 [pFork 7 21]),
  ("otherVersion", commercial 7 20 [pFork 8 19]),
  ("between", {version := 7, work := .modified, events := [pSale 1, pSale 3], reports := [pFork 7 2]}),
  ("unknown", {version := 7, work := .modified, events := [⟨7, 20, .service, none, false⟩]})]

private def results (rule : Rule) := casesToCheck.map fun (_, r) => evaluate rule r

private def expected (sameDay between : Verdict) : List Verdict :=
  [.clear, .violation, sameDay, .violation, .violation, between, .review]

example : results base = expected .clear .violation := by decide
example : results ⟨.earliest, .strict⟩ = expected .violation .violation := by decide
example : results ⟨.latest, .inclusive⟩ = expected .clear .clear := by decide
example : results ⟨.latest, .strict⟩ = expected .violation .clear := by decide

private def uncertainSale : Release :=
  { version := 7, work := .modified, reports := [pFork 7 2],
    events := [pSale 1, ⟨7, 3, .service, none, false⟩] }

example : evaluate ⟨.latest, .inclusive⟩ uncertainSale = .review := by decide
example : evaluate base uncertainSale = .violation := by decide

namespace Permission

structure Policy where
  deadline : Rule
  delegated : Bool
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

def policy : Policy := ⟨base, true⟩

inductive Act where
  | use | reproduce | modify | distribute
  deriving DecidableEq

structure Scope where
  actor : Nat
  version : Nat
  act : Act
  deriving DecidableEq

inductive Evidence where
  | absent | partialSignatures | oral | holders | delegate | unknown
  deriving DecidableEq, Lean.ToJson

structure Claim where
  target : Scope
  evidence : Evidence

inductive Reason where
  | ordinary | holders | delegate | unresolved
  deriving DecidableEq, Lean.ToJson

structure Decision where
  verdict : Verdict
  reason : Reason
  deriving DecidableEq, Lean.ToJson

def evidenceFor (query : Scope) (claim : Claim) (_publishesOrMaintains : Bool) : Evidence :=
  if query = claim.target then claim.evidence else .absent

def resolve (p : Policy) (ordinary : Verdict) : Evidence → Decision
  | .holders => ⟨.clear, .holders⟩
  | .delegate => if p.delegated then ⟨.clear, .delegate⟩ else ⟨ordinary, .ordinary⟩
  | .unknown => ⟨.review, .unresolved⟩
  | .absent | .partialSignatures | .oral => ⟨ordinary, .ordinary⟩

def decideAct (p : Policy) (actor : Nat) (act : Act) (r : Release)
    (c : Claim) (steward : Bool) : Decision :=
  resolve p (evaluate p.deadline r) (evidenceFor ⟨actor, r.version, act⟩ c steward)

def authority : Evidence → Authority
  | .holders | .delegate => .writtenByAll
  | .unknown => .unresolved
  | .absent | .partialSignatures | .oral => .standard

theorem agreement (actor : Nat) (act : Act) (r : Release) (c : Claim) (s : Bool) :
    (decideAct policy actor act r c s).verdict =
      underAuthority (authority (evidenceFor ⟨actor, r.version, act⟩ c s)) r := by
  unfold decideAct policy
  simp only [agrees]
  cases evidenceFor ⟨actor, r.version, act⟩ c s <;> rfl

theorem matching (actor : Nat) (act : Act) (r : Release) (e : Evidence) (s : Bool) :
    (decideAct policy actor act r ⟨⟨actor, r.version, act⟩, e⟩ s).verdict =
      underAuthority (authority e) r := by
  rw [agreement]
  simp [evidenceFor]

theorem unrelated (actor : Nat) (act : Act) (r : Release) (c : Claim) (s : Bool)
    (h : Scope.mk actor r.version act ≠ c.target) :
    decideAct policy actor act r c s = ⟨assess r, .ordinary⟩ := by
  simp only [decideAct, evidenceFor, if_neg h, policy, agrees]
  rfl

theorem stewardInvariant (actor : Nat) (act : Act) (r : Release) (c : Claim) :
    decideAct policy actor act r c true = decideAct policy actor act r c false := by rfl

theorem publicationAlone (actor : Nat) (act : Act) (r : Release) (target : Scope) :
    decideAct policy actor act r ⟨target, .absent⟩ true = ⟨assess r, .ordinary⟩ := by
  simp [decideAct, evidenceFor, policy, agrees, resolve]

#print axioms agreement
#print axioms matching
#print axioms unrelated
#print axioms stewardInvariant
#print axioms publicationAlone

-- Distinguishing permission test cases.
private def missed := commercial 7 20 []
private def onTime := commercial 7 20 [pFork 7 20]
private def uncertain : Release :=
  { version := 7, work := .modified, events := [⟨7, 20, .service, none, false⟩] }

private def fact (kind : Evidence) : Claim := ⟨⟨1, 7, .distribute⟩, kind⟩

private def testAct (actor : Nat) (act : Act) (r : Release) :=
  decideAct policy actor act r (fact .holders) false

example : testAct 1 .distribute missed = ⟨.clear, .holders⟩ := by decide
example : testAct 1 .modify missed = ⟨.violation, .ordinary⟩ := by decide
example : testAct 1 .distribute (commercial 8 20 []) = ⟨.violation, .ordinary⟩ := by decide
example : testAct 2 .distribute missed = ⟨.violation, .ordinary⟩ := by decide

private def kinds := [Evidence.absent, .partialSignatures, .oral, .holders, .delegate, .unknown]
private def histories := [onTime, missed, uncertain]

private def matrix (p : Policy) := kinds.map fun k =>
  (k, histories.map fun r => decideAct p 1 .distribute r (fact k) false)

private def ordinary : List Decision :=
  [⟨.clear, .ordinary⟩, ⟨.violation, .ordinary⟩, ⟨.review, .ordinary⟩]

example : matrix policy = [
    (.absent, ordinary), (.partialSignatures, ordinary), (.oral, ordinary),
    (.holders, List.replicate 3 ⟨.clear, .holders⟩),
    (.delegate, List.replicate 3 ⟨.clear, .delegate⟩),
    (.unknown, List.replicate 3 ⟨.review, .unresolved⟩)] := by decide

example : decideAct policy 1 .distribute missed (fact .absent) true =
    ⟨.violation, .ordinary⟩ := by decide
example : decideAct { policy with delegated := false } 1 .distribute missed
    (fact .delegate) false = ⟨.violation, .ordinary⟩ := by decide

end Permission
end Book.Policy
