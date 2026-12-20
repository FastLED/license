import Commercial
import Grants
import Remedies
import Distribution

open RC3

-- All other shared conditions met. Only the copyright condition fails directly.
example : grantConditions .copyright .clear (assess sold) .clear = .violation := by decide
example : grantConditions .patent .clear (assess sold) .clear = .clear := by decide
example : patentTerminationTrigger .clear (assess sold) .clear = .review := by decide
example : patentTerminationTrigger .clear .clear .violation = .review := by decide
example : patentTerminationTrigger .violation .clear .clear = .violation := by decide

-- A. Only an eligible election displaces an incompatible duty.
example : underAuthority (.recipientDistribution true false true true) sold = .clear := by decide
example : underAuthority (.recipientDistribution true true true true) sold = .violation := by decide
example : underAuthority (.recipientDistribution true false false true) sold = .violation := by decide
example : underAuthority (.recipientDistribution true false true false) sold = .violation := by decide
example : underAuthority .writtenByAll sold = .clear := by decide
example : underAuthority .unresolved sold = .review := by decide

-- B. Day 2 is too late even though there is another sale on day 3.
def repeated : Release := { sold with
  events := [{ sale with day := 1 }, { sale with day := 3 }]
  reports := [{ fork with day := 2 }] }
example : assess repeated = .violation := by decide
example : assess { repeated with reports := [{ fork with day := 0 }] } = .clear := by decide
example : assess { sold with reports := [{ fork with day := 21 }] } = .violation := by decide
example : assess { sold with reports := [{ fork with version := 6 }] } = .violation := by decide

-- C. Paid deliverable, no transfer of the retired tool itself.
def paid (kind : Activity) (material : Option Bool) : Release :=
  { sold with events := [{ sale with activity := kind, material, retired := true }] }
example : assess (paid .internalUse (some true)) = .violation := by decide
example : assess (paid .internalUse (some false)) = .clear := by decide
example : assess (paid .service none) = .review := by decide
example : assess (paid .service (some true)) = .violation := by decide
example : assess (paid .tiedFunding (some true)) = .violation := by decide
example : assess (paid .exempt (some true)) = .clear := by decide
example : assess { sold with work := .independent } = .clear := by decide
example : assess { sold with work := .unchanged } = .clear := by decide
example : assess { sold with work := .ambiguous } = .review := by decide

def reported (d : Disclosure) : Release := {sold with reports := [d]}
example : assess (reported {fork with route := .pullRequest}) = .clear := by decide
example : assess (reported {fork with complete := false}) = .violation := by decide
example : assess (reported {fork with publicAccess := false}) = .violation := by decide
example : assess (reported {fork with exactBase := false}) = .violation := by decide
example : assess (reported {fork with official := false}) = .violation := by decide
example : assess (reported {fork with route := .patch}) = .violation := by decide
example : assess (reported {fork with route := .patch, described := true}) = .clear := by decide
def alternate := reported {fork with route := .alternate, official := false}
example : assess alternate = .violation := by decide
example : assess {alternate with upstreamUsable := false} = .clear := by decide
example : publication .standard (reported fork) 51 .withdrawn = .violation := by decide
example : publication .standard (reported fork) 51 .preserved = .clear := by decide
example : continuity 50 (.interference (some 20) none) = .clear := by decide
example : continuity 51 (.interference (some 20) none) = .violation := by decide
example : continuity 51 (.interference (some 20) (some 50)) = .clear := by decide
example : continuity 51 (.interference (some 20) (some 19)) = .review := by decide
example : publication .standard sold 21 (.interference (some 20) none) = .violation := by decide

example : inclusion .adoption false = .violation := by decide
example : inclusion .source true = .clear := by decide
example : inclusion .sourceLocation false = .violation := by decide
example : inclusion .other false = .clear := by decide
example : advise (some true) false true = .eligible := by decide
example : advise (some true) false false = .prepare := by decide
example : warnOperator true (assess sold) = true := by decide
example : warnOperator true .clear = false := by decide

example : underAuthority (.recipientService true false true true)
    (paid .service (some true)) = .review := by decide
example : publication .standard (paid .service none) 21 .withdrawn = .review := by decide
example : blocked 7 20 50 fork true (some 20) none = .clear := by decide
example : blocked 7 19 50 fork true (some 20) none = .violation := by decide
example : blocked 7 20 51 fork true (some 20) none = .violation := by decide

example : locationLines true false = .violation := by decide
example : locationLines false false = .clear := by decide
example : locationLines true true = .clear := by decide
example : noticeDuty .agent .source false = .clear := by decide
example : noticeDuty .holder .adoption false = .violation := by decide
example : noticeDuty .operator .sourceLocation false = .violation := by decide
example : noticeDuty .distributor .source false = .violation := by decide

-- A buyer can receive source privately. This independently meets §3.2
-- under these facts, yet it cannot replace public disclosure for §11.3.
def supplied : ExecutableTerms :=
  ⟨⟨true,true,true,true,true⟩, true,true,true,true,0,0,true⟩
def deviceConditions (r : Release) :=
  grantConditions .copyright (executableTerms supplied) (assess r) (inclusion .source true)
example : executableTerms supplied = .clear := by decide
example : deviceConditions sold = .violation := by decide
example : deviceConditions (reported fork) = .clear := by decide
example : blocked 7 20 50 fork true (some 1) none = .review := by decide
example : blocked 7 20 50 fork true (some 20) (some 51) = .review := by decide

-- Missing awareness is distinct from evidence that the operator was unaware.
example : continuity 9999 (.interference none none) = .review := by decide
example : continuity 21 (.interference none (some 100)) = .review := by decide
example : publication .standard (reported fork) 1 .preserved = .review := by decide
