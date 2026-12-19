import Reciprocity
import Notice

open RC3

-- A user privately fixes FastLED, then sells a device with that version.
def privateFix : Release := { version := 7, work := .modified }
def sale : Event := { version := 7, day := 20, activity := .sale }
def sold : Release := { privateFix with events := [sale] }

example : assess privateFix = .clear := by decide
example : assess sold = .violation := by decide

-- Fundamental test 1. A timely, complete upstream fork suffices without a PR.
def fork : Disclosure := {
  version := 7, day := 20, route := .fork, publicAccess := true,
  complete := true, exactBase := true, official := true }
example : assess { sold with reports := [fork] } = .clear := by decide

-- Fundamental test 2. The agent must withhold a patch without operator approval.
example : advise none false true = .escalate := by decide
example : advise (some true) true true = .escalate := by decide
