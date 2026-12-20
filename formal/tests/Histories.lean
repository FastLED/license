import History

open RC3

private def removed : Loss := ⟨21, .intentional, some false, none, false, none⟩
private def outage : Loss := {removed with cause := .outsideControl, aware := some 22}
private def sold : Event := ⟨7,20,.sale,none,false⟩
private def fork : Disclosure := ⟨7,20,.fork,true,true,true,true,false⟩
private def version : VersionHistory := ⟨7,.modified,true,[]⟩
private def audit (day : Nat) (losses : List Loss) : History :=
  ⟨"acme",day,true,[{version with losses}],[sold],[fork],true⟩

-- The shared inventory includes a second sale. An absent classification
-- requires review, and a known second modification needs its own report.
private def two : History := {(audit 21 []) with events := [sold, {sold with version := 8}]}
#guard (replay two).verdict == .review
#guard (replay two).versions.length == 2
#guard (replay {two with versions := [version,{version with version := 8}]}).verdict == .violation
#guard (replay {(audit 21 []) with inventoryComplete := false}).verdict == .review
#guard (replay {(audit 21 []) with versions := [{version with evidenceComplete := false}]}).verdict == .review
#guard (replay (audit 21 [])).verdict == .clear
#guard (replay {(audit 21 []) with reports := [{fork with day := 21}]}).verdict == .violation

-- A closed PR preserving the full delta is sufficient. A partial merge
-- without the unmerged remainder is not. Failed fetches don't prove intent.
#guard (replay {(audit 21 [{removed with retained := some true}]) with
    reports := [fork, {fork with route := .pullRequest}]}).verdict == .clear
#guard (replay {(audit 21 [removed]) with
    reports := [fork, {fork with route := .pullRequest, complete := false}]}).verdict == .violation
#guard (replay (audit 21 [{removed with cause := .unknown, retained := none}])).verdict == .review
#guard (replay (audit 22 [{removed with restored := some 22}])).verdict == .violation

#guard (replay (audit 52 [outage])).verdict == .clear
#guard (replay (audit 52 [outage])).versions.any (·.grace)
#guard (replay (audit 53 [outage])).verdict == .violation
#guard (replay (audit 9999 [{outage with aware := none}])).verdict == .review
#guard (replay (audit 9999 [{outage with aware := none, unaware := true}])).verdict == .clear
#guard (replay (audit 60 [{outage with restored := some 52}])).verdict == .clear
#guard (replay (audit 60 [{outage with restored := some 53},
    {outage with day := 54, aware := some 55}])).verdict == .violation

private def invalid (h : History) : Bool := h.validate.toOption.isNone
#guard invalid (audit 21 [outage])
#guard invalid (audit 52 [{outage with restored := some 53, aware := none}])
#guard invalid (audit 52 [{outage with aware := some 20}])
#guard invalid (audit 52 [{outage with restored := some 21}])
#guard invalid (audit 52 [{outage with unaware := true}])
#guard invalid (audit 52 [outage, {outage with day := 42, aware := some 43}])
#guard invalid (audit 52 [{removed with day := 19}])
#guard invalid {(audit 21 []) with events := [{sold with day := 22}]}
#guard invalid {(audit 21 []) with reports := [{fork with day := 22}]}
#guard invalid {(audit 21 []) with versions := [version, version]}

-- Incomplete records can't erase an evidenced breach. Nor does a
-- possible trigger establish a definite breach for an uncertain act.
#guard (replay {(audit 21 []) with
    versions := [{version with evidenceComplete := false, losses := [removed]}]}).verdict == .violation
#guard (replay (audit 21 [{removed with retained := none}])).verdict == .review
#guard (replay {(audit 21 [removed]) with
    events := [{sold with activity := .service}]}).verdict == .review
#guard (replay {(audit 21 [removed]) with events := []}).verdict == .clear
#guard (replay (audit 22 [{removed with restored := some 22}])).versions.any (·.available == some true)
#guard invalid {(audit 22 [removed]) with reports := [fork, {fork with day := 22}]}
#guard invalid {(audit 22 []) with events := [sold, {sold with day := 19}]}
#guard invalid {(audit 22 []) with reports := [fork, {fork with day := 19}]}
-- A surviving full copy means no outage to restore. A spurious restoration
-- could otherwise overlap a later, genuine withdrawal.
#guard invalid (audit 60 [{removed with retained := some true, restored := some 55},
  {removed with day := 30}])
