import Domain

namespace RC3

-- §3.1. Evaluate per distribution of Covered Software, including Modifications.
structure SourceTerms where
  underLicense : Bool
  recipientsInformed : Bool
  copyInstructions : Bool
  unrestricted : Bool
  fullLicense : Bool

def sourceTerms (s : SourceTerms) : Verdict :=
  if s.underLicense && s.recipientsInformed && s.copyInstructions &&
      s.unrestricted && s.fullLicense then .clear else .violation

-- §§3.2, 11.3(h). Check the actual source offer even for a public PR.
-- Price and cost use the same units. Executable terms may otherwise vary.
structure ExecutableTerms where
  source : SourceTerms
  available : Bool
  informed : Bool
  reasonable : Bool
  timely : Bool
  price : Nat
  cost : Nat
  preservesSourceRights : Bool

def executableTerms (e : ExecutableTerms) : Verdict :=
  if e.available && e.informed && e.reasonable && e.timely &&
      e.price ≤ e.cost && e.preservesSourceRights then sourceTerms e.source else .violation

-- §§1.5, 1.7, 1.12, 3.3. Initial distribution of a Larger Work.
-- qualifyingCombination requires the same applicable Secondary License.
def largerWorkTerms (coveredTerms : Verdict)
    (additionalLicense qualifyingCombination exhibitB : Bool) : Verdict :=
  if additionalLicense && (!qualifyingCombination || exhibitB) then .violation else coveredTerms

-- §3.4. Classify each change. necessaryCorrection is limited to the extent
-- required for known factual inaccuracies. Separately check §11.7(a).
inductive NoticeEdit where
  | unchanged | necessaryCorrection | pointerOnly | substantive

def noticeChange (edit : NoticeEdit) (included : Bool) : Verdict :=
  match edit with
  | .unchanged | .necessaryCorrection => .clear
  | .pointerOnly => if included then .clear else .violation
  | .substantive => .violation

-- §3.5. An offer carries an indemnity for every Contributor. The last
-- argument checks performance of any resulting obligation to date.
def additionalTerms (offered ownBehalf clearlySole indemnified : Bool) : Verdict :=
  if offered && !(ownBehalf && clearlySole && indemnified) then .violation else .clear

inductive Barrier where
  | bindingLaw | privateContract | uncertain

-- §4. Scope this to the affected code and obligation only. bindingLaw means
-- impossibility due to statute, order or regulation. description covers both
-- limitations and affected code in a text file with every distribution.
def impossibility (cause : Barrier) (ordinary : Verdict)
    (maximumCompliance description intelligible detailProhibited : Bool) : Verdict :=
  match cause with
  | .privateContract => ordinary
  | .uncertain => .review
  | .bindingLaw =>
    if maximumCompliance && description && (intelligible || detailProhibited)
    then .clear else .violation

theorem executableNeedsSource (e : ExecutableTerms) (h : executableTerms e = .clear) :
    sourceTerms e.source = .clear ∧ e.informed = true ∧ e.price ≤ e.cost := by
  simp [executableTerms] at h
  grind

theorem largerWorkPreservesViolation (add qualifies incompatible : Bool) :
    largerWorkTerms .violation add qualifies incompatible = .violation := by
  simp [largerWorkTerms]

theorem confidentialityNoException (ordinary : Verdict) (m d i p : Bool) :
    impossibility .privateContract ordinary m d i p = ordinary := rfl

private def intact : SourceTerms := ⟨true, true, true, true, true⟩
example : sourceTerms intact = .clear := by decide
example : sourceTerms { intact with fullLicense := false } = .violation := by decide
private def binary : ExecutableTerms := ⟨intact, true, true, true, true, 4, 4, true⟩
example : executableTerms binary = .clear := by decide
example : executableTerms { binary with price := 5 } = .violation := by decide
example : executableTerms { binary with informed := false } = .violation := by decide
example : executableTerms { binary with source := { intact with unrestricted := false } } =
    .violation := by decide
example : largerWorkTerms .clear true true false = .clear := by decide
example : largerWorkTerms .clear true true true = .violation := by decide
example : noticeChange .pointerOnly true = .clear := by decide
example : noticeChange .pointerOnly false = .violation := by decide
example : noticeChange .necessaryCorrection false = .clear := by decide
example : noticeChange .substantive true = .violation := by decide
example : additionalTerms true true false true = .violation := by decide
example : additionalTerms true true true true = .clear := by decide
example : impossibility .privateContract .violation true true true true = .violation := by decide
example : impossibility .bindingLaw .violation true true true false = .clear := by decide
example : impossibility .bindingLaw .violation true false true false = .violation := by decide
end RC3
