import Domain

namespace RC3

-- §§11.7(a,c), Exhibit C. Inclusion means carrying the whole unchanged text.
inductive Delivery where
  | adoption | source | sourceLocation | other
  deriving DecidableEq

def inclusion (delivery : Delivery) (intact : Bool) : Verdict :=
  if delivery == .other || intact then .clear else .violation

-- Exhibit C is operating guidance. No IO here, including for eligible patches.
inductive Advice where
  | escalate | prepare | eligible
  deriving Repr, DecidableEq, Lean.ToJson

def advise (confirmed : Option Bool) (confidential ready : Bool) : Advice :=
  if confirmed != some true || confidential then .escalate
  else if ready then .eligible else .prepare

def warnOperator (beforeMonetization : Bool) (status : Verdict) : Bool :=
  beforeMonetization && status != .clear

theorem noUnauthorizedRelease (auth : Option Bool) (secret ready : Bool)
    (missing : auth ≠ some true) : advise auth secret ready = .escalate := by
  simp [advise, missing]

theorem noConfidentialRelease (auth : Option Bool) (ready : Bool) :
    advise auth true ready = .escalate := by simp [advise]

theorem mustCarry (kind : Delivery) (covered : kind ≠ .other) :
    inclusion kind false = .violation := by simp [inclusion, covered]

-- The holder here is the initial Contributor. For a covered delivery,
-- evaluate the responsible entity separately from its automated reader.
def noticeDuty (role : Role) (delivery : Delivery) (intact : Bool) : Verdict :=
  match role with
  | .agent => .clear
  | _ => inclusion delivery intact

end RC3
