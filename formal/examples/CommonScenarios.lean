/-
  Common FastLED Reciprocal License (RC3) scenarios translated into Lean 4
  and compiled directly against the formal license contract.

  Run from the repository root (zero bash):
    uv run --script formal/cli.py check-scenario formal/examples/CommonScenarios.lean
-/
import Reciprocity
import Grants
import Distribution
import Notice

open RC3

-- 1. Unchanged library shipped in a commercial product (§§11.1-11.2) -> COMPLIANT
def unchangedCommercial : Release := {
  version := 7
  work := .unchanged
  events := [{ version := 7, day := 20, activity := .sale }]
  reports := []
}

theorem scenario1_unchanged_commercial_is_clear :
    assess unchangedCommercial = .clear := by decide

-- 2. Private R&D / hobby modification with no monetization (§11.1(i), §11.3(a)) -> COMPLIANT
def privatePrototype : Release := {
  version := 7
  work := .modified
  events := []
  reports := []
}

theorem scenario2_private_rd_is_clear :
    assess privatePrototype = .clear := by decide

-- 3. Commercial device with modified library + complete exact-base public fork on Day 20 -> COMPLIANT
def day20Sale : Event := { version := 7, day := 20, activity := .sale }

def timelyPublicFork : Disclosure := {
  version := 7
  day := 20
  route := .fork
  publicAccess := true
  complete := true
  official := true
  exactBase := true
}

def commercialTimelyFork : Release := {
  version := 7
  work := .modified
  events := [day20Sale]
  reports := [timelyPublicFork]
}

theorem scenario3_timely_public_fork_is_clear :
    assess commercialTimelyFork = .clear := by decide

-- 4. Commercial device with modified library, keeping patches private (or buyer-only §3.2) -> VIOLATION
def commercialNoPublicSource : Release := {
  version := 7
  work := .modified
  events := [day20Sale]
  reports := []
}

def buyerSourceOnly : ExecutableTerms :=
  ⟨⟨true, true, true, true, true⟩, true, true, true, true, 0, 0, true⟩

theorem scenario4_private_commercial_sale_is_violation :
    assess commercialNoPublicSource = .violation := by decide

theorem scenario4b_buyer_only_source_still_violates_copyright_condition :
    grantConditions .copyright (executableTerms buyerSourceOnly)
      (assess commercialNoPublicSource) (inclusion .source true) = .violation := by decide

-- 5. Retired internal build tool materially used to ship a paid product without publishing -> VIOLATION
def retiredInternalTool : Release := {
  version := 7
  work := .modified
  events := [{
    version := 7
    day := 20
    activity := .internalUse
    material := some true
    retired := true
  }]
  reports := []
}

theorem scenario5_retired_internal_tool_is_violation :
    assess retiredInternalTool = .violation := by decide

-- 6a. Late public fork (published Day 21 for a Day 20 sale, §11.3(f)) -> VIOLATION
def latePublicFork : Release := {
  version := 7
  work := .modified
  events := [day20Sale]
  reports := [{ timelyPublicFork with day := 21 }]
}

theorem scenario6a_late_publication_is_violation :
    assess latePublicFork = .violation := by decide

-- 6b. Compliant on Day 20, then intentionally deletes the sole public copy on Day 21 (§11.3(d)) -> VIOLATION
theorem scenario6b_intentional_withdrawal_is_violation :
    publication .standard commercialTimelyFork 21 .withdrawn = .violation := by decide

-- 7. AI coding agent publication safety boundary (Exhibit C / §11.7)
theorem scenario7a_agent_without_operator_approval_must_escalate :
    advise none false true = .escalate := by decide

theorem scenario7b_agent_with_confidential_files_must_escalate :
    advise (some true) true true = .escalate := by decide

theorem scenario7c_agent_with_approval_and_clean_tree_is_eligible :
    advise (some true) false true = .eligible := by decide

-- Print evaluated verdicts when compiled via `formal/cli.py check-scenario`
#eval IO.println s!"Scenario 1  (unchanged commercial product)     : {repr (assess unchangedCommercial)}"
#eval IO.println s!"Scenario 2  (private R&D modification)         : {repr (assess privatePrototype)}"
#eval IO.println s!"Scenario 3  (modified + Day 20 public fork)    : {repr (assess commercialTimelyFork)}"
#eval IO.println s!"Scenario 4  (modified + private/buyer-only)    : {repr (assess commercialNoPublicSource)}"
#eval IO.println s!"Scenario 5  (retired internal commercial tool) : {repr (assess retiredInternalTool)}"
#eval IO.println s!"Scenario 6a (late Day 21 public fork)          : {repr (assess latePublicFork)}"
#eval IO.println s!"Scenario 6b (Day 21 intentional withdrawal)    : {repr (publication .standard commercialTimelyFork 21 .withdrawn)}"
#eval IO.println s!"Scenario 7  (AI agent without approval)        : {repr (advise none false true)}"
