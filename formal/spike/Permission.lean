import Clause

namespace Spike.Permission
open RC3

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

-- A claim summarizes evidence for one candidate scope. Unknown applicability
-- is recorded against the query, never inferred from another operator's facts.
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
end Spike.Permission
