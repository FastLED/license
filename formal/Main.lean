import Notice
import History
import Receipt

open RC3 Lean

def verdictStatus : Verdict → UInt32
  | .clear => 0
  | .violation => 1
  | .review => 3

def verdict (scope : String) (version : Nat) (v : Verdict) : Json × UInt32 :=
  (Json.mkObj [("scope", toJson scope), ("version", toJson version), ("verdict", toJson v)],
    verdictStatus v)

def runQuery (j : Json) : Except String (Json × UInt32) := do
  match ← j.getObjValAs? String "query" with
  | "history" =>
    let result := replay (← decodeHistory j)
    return (toJson result, verdictStatus result.verdict)
  | "receipt" =>
    let act ← (← strictJson Pilot.Act j).validate
    let result := Pilot.assess act
    let code := match result.verdict with
      | .pass | .outside => 0
      | .fail => 1
      | .pending | .review => 3
    return ((toJson result).setObjVal! "scope" (toJson "rc4.pilot"), code)
  | "release" =>
    let r ← (← strictJson Release j).validate
    return verdict "rc3.initial_disclosure" r.version (assess r)
  | "distribution" =>
    -- Q7 from the pilot only. null means no publication.
    let d ← strictJson DistributionQuery j
    unless d.version == 1 || d.version == 2 do throw "unsupported_version"
    let source := if d.version == 1 then d.source1 else d.source2
    return verdict "benchmark.Q7" d.version (if source.any (· ≤ d.day) then .clear else .violation)
  | "publish" =>
    let p ← strictJson PublishQuery j
    let advice := advise p.authorized p.confidential p.ready
    return (Json.mkObj [("scope", toJson "rc3.publication_advice"), ("advice", toJson advice)],
      if advice == .eligible then 0 else 3)
  | "attestation" =>
    let rJson ← j.getObjVal? "release"
    let aJson ← j.getObjVal? "authority"
    let pJson ← j.getObjVal? "publish"
    let r ← (← strictJson Release rJson).validate
    let a : Authority ← fromJson? aJson
    let p ← strictJson PublishQuery pJson
    let v := underAuthority a r
    let advice := advise p.authorized p.confidential p.ready
    let out := Json.mkObj [
      ("scope", toJson "rc3.attestation"),
      ("version", toJson r.version),
      ("verdict", toJson v),
      ("advice", toJson advice)
    ]
    return (out, verdictStatus v)
  | _ => throw "unsupported_query"

def main : IO UInt32 := do
  let input ← (← IO.getStdin).readToEnd
  match Json.parse input >>= runQuery with
  | .error reason =>
    IO.println (Json.mkObj [("error", toJson reason)]).compress
    return 2
  | .ok (answer, status) =>
    IO.println answer.compress
    return status
