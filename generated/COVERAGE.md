# 1.0-rc3 generation & verification coverage

**Verified RC3 build.** Compiled RC3 reproduces root [LICENSE](../LICENSE) and the [frozen draft](https://github.com/FastLED/license/blob/6eceaa2b65dd138b94145e0eee74c25a917acc60/LICENSE) byte for byte, including layout and the informational guide. No new license version or adoption is implied. [Attorney review](../LEGAL-REVIEW.md) is separate.

Companion human-readable views: [Layered HTML Reader (Pages)](https://fastled.github.io/license/READER.html) · [Quickstart Guide](QUICKSTART.md) · [Interactive Checklist (Pages)](https://fastled.github.io/license/DECISION.html).

## Executive summary

- **Frozen RC3 SHA-256:** `c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67`
- **Units verified:** 171/171 ordered units from multiline Markdown sources (`formal/book/clauses/*.md`)
- **Lean normative rule slots:** 41/41 exported, English-realized, and round-trip verified by Lean (40 total Lean theorems across [Normative.lean](../formal/book/Normative.lean), [Rules.lean](../formal/book/Rules.lean), and [Guide.lean](../formal/book/Guide.lean))

| Verification category | Units | Meaning |
| --- | ---: | --- |
| **Lean-verified logic** | 33 | Compiled from typed Lean normative IR & round-trip checked |
| **Model projection** | 67 | Covered by maintained Lean module predicates & scenarios |
| **Human-supplied fact / review** | 9 | Requires human factual classification or counsel review |
| **Attorney-reviewed prose** | 10 | Reviewed legal prose/disclaimers (§§2.5, 6–9, 10.3, 11.5) |
| **Informational guide** | 12 | Non-binding reader overview |
| **Layout / notice boilerplate** | 40 | Titles, front matter, and structural headers |

## Section-by-section summary

| Section | Units | Lean slots | Verified rule slots | Verification categories |
| --- | ---: | ---: | --- | --- |
| Front Matter & Draft Identity | 8 | 0 | — | Layout / notice boilerplate |
| Informational Quick Guide | 12 | 0 | — | Informational guide |
| Section 1 — Core Definitions (MPL Base) | 19 | 2 | control, ownership | Attorney-reviewed prose, Layout / notice boilerplate, Lean-verified logic, Model projection |
| Section 2 — License Grants & Conditions | 23 | 5 | grant, patent_removed, patent_combo, patent_absent, track | Attorney-reviewed prose, Layout / notice boilerplate, Lean-verified logic, Model projection |
| Section 3 — Distribution Responsibilities | 13 | 5 | source_restrict, source, charge, exec_rights, notice_alter | Layout / notice boilerplate, Lean-verified logic, Model projection |
| Section 4 — Statutory Impossibility | 4 | 1 | impossibility_nda | Human-supplied fact / review, Layout / notice boilerplate, Lean-verified logic |
| Section 5 — Termination & Reinstatement | 6 | 6 | notice, cure, repeat_writing, patent_defenses, patent_scope_term, survival | Human-supplied fact / review, Layout / notice boilerplate, Lean-verified logic |
| Section 6 — Disclaimer of Warranty | 1 | 0 | — | Attorney-reviewed prose |
| Section 7 — Limitation of Liability | 1 | 0 | — | Attorney-reviewed prose |
| Section 8 — Litigation & Venue | 2 | 0 | — | Attorney-reviewed prose, Layout / notice boilerplate |
| Section 9 — Miscellaneous | 2 | 0 | — | Attorney-reviewed prose, Layout / notice boilerplate |
| Section 10 — Versions of the License | 9 | 2 | omitted, incompat_attach | Attorney-reviewed prose, Layout / notice boilerplate, Lean-verified logic, Model projection |
| Section 11 — Reciprocal Terms | 46 | 18 | service_material, internal_material, funding_material, exclusions_polarity, cond_polarity, boundary, choice, route, fork, patch_desc, fallback_guard, withdraw_prohibit, interference, holders, delegated, election, inclusion, agent | Attorney-reviewed prose, Human-supplied fact / review, Layout / notice boilerplate, Lean-verified logic, Model projection |
| Exhibit A — Source Code Form License Notice | 11 | 0 | — | Model projection |
| Exhibit B — Secondary-License Opt-Out Notice | 2 | 0 | — | Model projection |
| Exhibit C — Generic AI Coding Agent Notice | 12 | 2 | agent_confirm, agent_secrets | Lean-verified logic, Model projection |

## Full unit ledger

Each row links to exact output lines and the editable multiline clause source. [inventory.tsv](../formal/book/inventory.tsv) tracks semantic unit IDs without hardcoded byte offsets, while [rc3_golden.tsv](../formal/book/rc3_golden.tsv) pins per-unit RC3 digests. Defined terms are listed by human-readable name.

| Unit | Source | Status | Lean slots | Cross-references | Defined terms used | Clause map |
| --- | --- | --- | --- | --- | --- | --- |
| [logo](../LICENSE#L1-L30) | [grants](../formal/book/clauses/grants.md#L3) | Layout / notice boilerplate | — | — | — | layout/text |
| [title](../LICENSE#L31-L33) | [grants](../formal/book/clauses/grants.md#L34) | Layout / notice boilerplate | — | — | License | layout/text |
| [origin](../LICENSE#L34-L41) | [grants](../formal/book/clauses/grants.md#L38) | Layout / notice boilerplate | — | A, B, C, MPL-10.3, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 | License | layout/text |
| [inclusion](../LICENSE#L42-L44) | [grants](../formal/book/clauses/grants.md#L47) | Layout / notice boilerplate | — | C, 11.7 | License | layout/text |
| [authority](../LICENSE#L45-L50) | [grants](../formal/book/clauses/grants.md#L51) | Layout / notice boilerplate | — | A | License | layout/text |
| [spdx](../LICENSE#L51-L52) | [grants](../formal/book/clauses/grants.md#L58) | Layout / notice boilerplate | — | — | — | layout/text |
| [identifier](../LICENSE#L53-L54) | [grants](../formal/book/clauses/grants.md#L61) | Layout / notice boilerplate | — | — | — | layout/text |
| [status](../LICENSE#L55-L58) | [grants](../formal/book/clauses/grants.md#L64) | Layout / notice boilerplate | — | — | — | layout/text |
| [guide](../LICENSE#L59-L61) | [grants](../formal/book/clauses/grants.md#L69) | Informational guide | — | — | — | informational |
| [guide.priority](../LICENSE#L62-L65) | [grants](../formal/book/clauses/grants.md#L73) | Informational guide | — | A, B, C, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 | — | informational |
| [guide.fee](../LICENSE#L66-L68) | [grants](../formal/book/clauses/grants.md#L78) | Informational guide | — | — | License, You | informational |
| [guide.scope](../LICENSE#L69-L71) | [grants](../formal/book/clauses/grants.md#L82) | Informational guide | — | 11.3 | Covered Software, Modified Covered Software | informational |
| [guide.return](../LICENSE#L72-L78) | [grants](../formal/book/clauses/grants.md#L86) | Informational guide | — | 11.3 | You, Modified Covered Software, Monetization Event, Compliance Source | informational |
| [guide.education](../LICENSE#L79-L84) | [grants](../formal/book/clauses/grants.md#L94) | Informational guide | — | 11.1 | Modified Covered Software | informational |
| [guide.secondary](../LICENSE#L85-L90) | [grants](../formal/book/clauses/grants.md#L101) | Informational guide | — | B, 3.3 | Covered Software, Secondary License, License | informational |
| [guide.permission](../LICENSE#L91-L95) | [grants](../formal/book/clauses/grants.md#L108) | Informational guide | — | — | License | informational |
| [guide.routes](../LICENSE#L96-L98) | [grants](../formal/book/clauses/grants.md#L114) | Informational guide | — | — | Upstream Repository, Official Reporting Location | informational |
| [guide.fork](../LICENSE#L99-L99) | [grants](../formal/book/clauses/grants.md#L118) | Informational guide | — | — | Upstream Repository | informational |
| [guide.change](../LICENSE#L100-L100) | [grants](../formal/book/clauses/grants.md#L121) | Informational guide | — | — | Your, Covered Software | informational |
| [guide.submit](../LICENSE#L101-L103) | [grants](../formal/book/clauses/grants.md#L124) | Informational guide | — | — | Monetization Event | informational |
| [1](../LICENSE#L104-L106) | [grants](../formal/book/clauses/grants.md#L128) | Layout / notice boilerplate | — | — | — | layout/text |
| [1.1](../LICENSE#L107-L110) | [grants](../formal/book/clauses/grants.md#L132) | Model projection | — | — | Contributor, Covered Software | [projection](../formal/Grants.lean) |
| [1.2](../LICENSE#L111-L114) | [grants](../formal/book/clauses/grants.md#L137) | Model projection | — | — | Contributor Version, Contribution, Contributor | [projection](../formal/Grants.lean) |
| [1.3](../LICENSE#L115-L117) | [grants](../formal/book/clauses/grants.md#L142) | Model projection | — | — | Contribution, Covered Software, Contributor | [projection](../formal/Grants.lean) |
| [1.4](../LICENSE#L118-L125) | [grants](../formal/book/clauses/grants.md#L146) | Model projection | — | A | Covered Software, Source Code Form, Contributor, Executable Form, Modifications, License | [projection](../formal/Grants.lean) |
| [1.5](../LICENSE#L126-L129) | [grants](../formal/book/clauses/grants.md#L155) | Model projection | — | B | Incompatible With Secondary Licenses, Contributor, Covered Software | [projection](../formal/Grants.lean) |
| [1.6](../LICENSE#L130-L132) | [grants](../formal/book/clauses/grants.md#L160) | Model projection | — | — | Executable Form, Source Code Form | [projection](../formal/Grants.lean) |
| [1.7](../LICENSE#L133-L136) | [grants](../formal/book/clauses/grants.md#L164) | Model projection | — | — | Larger Work, Covered Software | [projection](../formal/Grants.lean) |
| [1.8](../LICENSE#L137-L140) | [grants](../formal/book/clauses/grants.md#L169) | Attorney-reviewed prose | — | A, B, C, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 | License | [prose](../formal/Grants.lean) |
| [1.9](../LICENSE#L141-L145) | [grants](../formal/book/clauses/grants.md#L174) | Model projection | — | — | Licensable, License | [projection](../formal/Grants.lean) |
| [1.10](../LICENSE#L146-L148) | [grants](../formal/book/clauses/grants.md#L180) | Model projection | — | — | Modifications | [projection](../formal/Grants.lean) |
| [1.10(a)](../LICENSE#L149-L152) | [grants](../formal/book/clauses/grants.md#L184) | Model projection | — | — | Source Code Form, Covered Software | [projection](../formal/Grants.lean) |
| [1.10(b)](../LICENSE#L153-L155) | [grants](../formal/book/clauses/grants.md#L189) | Model projection | — | — | Source Code Form, Covered Software | [projection](../formal/Grants.lean) |
| [1.11](../LICENSE#L156-L163) | [grants](../formal/book/clauses/grants.md#L193) | Model projection | — | — | Patent Claims, Contributor, Licensable, License, Contribution, Contributor Version | [projection](../formal/Grants.lean) |
| [1.12](../LICENSE#L164-L169) | [grants](../formal/book/clauses/grants.md#L202) | Model projection | — | — | Secondary License, License | [projection](../formal/Grants.lean) |
| [1.13](../LICENSE#L170-L172) | [grants](../formal/book/clauses/grants.md#L209) | Model projection | — | — | Source Code Form | [projection](../formal/Grants.lean) |
| [1.14](../LICENSE#L173-L177) | [grants](../formal/book/clauses/grants.md#L213) | Model projection | — | — | You, Your, License | [projection](../formal/Grants.lean) |
| [1.14(a)](../LICENSE#L177-L179) | [grants](../formal/book/clauses/grants.md#L220) | Model projection | — | — | — | [projection](../formal/Grants.lean) |
| [1.14(b)](../LICENSE#L179-L182) | [grants](../formal/book/clauses/grants.md#L225) | Lean-verified logic | control, ownership | — | — | [projection](../formal/Grants.lean) |
| [2](../LICENSE#L183-L185) | [grants](../formal/book/clauses/grants.md#L230) | Layout / notice boilerplate | — | — | License | layout/text |
| [2.1](../LICENSE#L186-L187) | [grants](../formal/book/clauses/grants.md#L234) | Layout / notice boilerplate | — | — | — | layout/text |
| [2.1.grant](../LICENSE#L188-L190) | [grants](../formal/book/clauses/grants.md#L237) | Model projection | — | — | Contributor, You | [projection](../formal/Grants.lean) |
| [2.1(a)](../LICENSE#L191-L196) | [grants](../formal/book/clauses/grants.md#L241) | Model projection | — | — | Licensable, Contributor, Contribution, Modifications, Larger Work | [projection](../formal/Grants.lean) |
| [2.1(b)](../LICENSE#L197-L200) | [grants](../formal/book/clauses/grants.md#L248) | Model projection | — | — | Patent Claims, Contributor, Contribution, Contributor Version | [projection](../formal/Grants.lean) |
| [2.2](../LICENSE#L201-L202) | [grants](../formal/book/clauses/grants.md#L253) | Layout / notice boilerplate | — | — | — | layout/text |
| [2.2.date](../LICENSE#L203-L206) | [grants](../formal/book/clauses/grants.md#L256) | Lean-verified logic | grant | 2.1 | Contribution, Contributor | [projection](../formal/Grants.lean) |
| [2.3](../LICENSE#L207-L208) | [grants](../formal/book/clauses/grants.md#L261) | Layout / notice boilerplate | — | — | — | layout/text |
| [2.3.limits](../LICENSE#L209-L214) | [grants](../formal/book/clauses/grants.md#L264) | Model projection | — | 2, 2.1(b) | License, Covered Software, Contributor | [projection](../formal/Grants.lean) |
| [2.3(a)](../LICENSE#L215-L217) | [grants](../formal/book/clauses/grants.md#L271) | Lean-verified logic | patent_removed | — | Contributor, Covered Software | [projection](../formal/Grants.lean) |
| [2.3(b)](../LICENSE#L218-L218) | [grants](../formal/book/clauses/grants.md#L275) | Model projection | — | — | — | [projection](../formal/Grants.lean) |
| [2.3(b)(i)](../LICENSE#L218-L219) | [grants](../formal/book/clauses/grants.md#L278) | Model projection | — | — | Your, Covered Software | [projection](../formal/Grants.lean) |
| [2.3(b)(ii)](../LICENSE#L219-L222) | [grants](../formal/book/clauses/grants.md#L282) | Lean-verified logic | patent_combo | — | Contribution, Contributor Version | [projection](../formal/Grants.lean) |
| [2.3(c)](../LICENSE#L223-L225) | [grants](../formal/book/clauses/grants.md#L287) | Lean-verified logic | patent_absent | — | Patent Claims, Covered Software, Contribution | [projection](../formal/Grants.lean) |
| [2.3.marks](../LICENSE#L226-L230) | [grants](../formal/book/clauses/grants.md#L291) | Model projection | — | 3.4, 11.5 | License, Contributor | [projection](../formal/Grants.lean) |
| [2.4](../LICENSE#L231-L232) | [grants](../formal/book/clauses/grants.md#L297) | Layout / notice boilerplate | — | — | License | layout/text |
| [2.4.scope](../LICENSE#L233-L237) | [grants](../formal/book/clauses/grants.md#L300) | Model projection | — | 10.2 | Contributor, Your, Covered Software, License | [projection](../formal/Grants.lean) |
| [2.5](../LICENSE#L238-L239) | [grants](../formal/book/clauses/grants.md#L306) | Layout / notice boilerplate | — | — | — | layout/text |
| [2.5.belief](../LICENSE#L240-L243) | [grants](../formal/book/clauses/grants.md#L309) | Attorney-reviewed prose | — | — | Contributor, Contribution, License | [prose](../formal/Grants.lean) |
| [2.6](../LICENSE#L244-L245) | [grants](../formal/book/clauses/grants.md#L314) | Layout / notice boilerplate | — | — | — | layout/text |
| [2.6.rights](../LICENSE#L246-L249) | [grants](../formal/book/clauses/grants.md#L317) | Model projection | — | — | License, You | [projection](../formal/Grants.lean) |
| [2.7](../LICENSE#L250-L251) | [grants](../formal/book/clauses/grants.md#L322) | Layout / notice boilerplate | — | — | — | layout/text |
| [2.7.conditions](../LICENSE#L252-L256) | [grants](../formal/book/clauses/grants.md#L325) | Lean-verified logic | track | 3.1, 3.2, 3.3, 3.4, 2.1, 11.3, 11.7(a), 2.1(a), 2.1(b) | — | [input/review](../formal/Grants.lean) |
| [3](../LICENSE#L257-L259) | [distribution](../formal/book/clauses/distribution.md#L3) | Layout / notice boilerplate | — | — | — | layout/text |
| [3.1](../LICENSE#L260-L261) | [distribution](../formal/book/clauses/distribution.md#L7) | Layout / notice boilerplate | — | — | — | layout/text |
| [3.1.source](../LICENSE#L262-L270) | [distribution](../formal/book/clauses/distribution.md#L10) | Lean-verified logic | source_restrict | 11 | Covered Software, Source Code Form, Modifications, You, License | [projection](../formal/Distribution.lean) |
| [3.2](../LICENSE#L271-L272) | [distribution](../formal/book/clauses/distribution.md#L20) | Layout / notice boilerplate | — | — | Executable Form | layout/text |
| [3.2.trigger](../LICENSE#L273-L274) | [distribution](../formal/book/clauses/distribution.md#L23) | Model projection | — | — | You, Covered Software, Executable Form | [projection](../formal/Distribution.lean) |
| [3.2(a)](../LICENSE#L275-L280) | [distribution](../formal/book/clauses/distribution.md#L26) | Lean-verified logic | source, charge | 3.1 | Covered Software, Source Code Form, You, Executable Form | [projection](../formal/Distribution.lean) |
| [3.2(b)](../LICENSE#L281-L285) | [distribution](../formal/book/clauses/distribution.md#L33) | Lean-verified logic | exec_rights | — | You, Executable Form, License, Source Code Form | [projection](../formal/Distribution.lean) |
| [3.3](../LICENSE#L286-L287) | [distribution](../formal/book/clauses/distribution.md#L39) | Layout / notice boilerplate | — | — | Larger Work | layout/text |
| [3.3.larger](../LICENSE#L288-L298) | [distribution](../formal/book/clauses/distribution.md#L42) | Model projection | — | 11.6 | You, Larger Work, Your, License, Covered Software, Secondary License, Incompatible With Secondary Licenses | [projection](../formal/Distribution.lean) |
| [3.4](../LICENSE#L299-L300) | [distribution](../formal/book/clauses/distribution.md#L54) | Layout / notice boilerplate | — | — | — | layout/text |
| [3.4.notices](../LICENSE#L301-L309) | [distribution](../formal/book/clauses/distribution.md#L57) | Lean-verified logic | notice_alter | 11.7(a) | You, Source Code Form, Covered Software | [projection](../formal/Distribution.lean) |
| [3.5](../LICENSE#L310-L311) | [distribution](../formal/book/clauses/distribution.md#L67) | Layout / notice boilerplate | — | — | — | layout/text |
| [3.5.terms](../LICENSE#L312-L325) | [distribution](../formal/book/clauses/distribution.md#L70) | Model projection | — | 3.5, 11 | You, Covered Software, Your, Contributor, License | [projection](../formal/Distribution.lean) |
| [4](../LICENSE#L326-L328) | [distribution](../formal/book/clauses/distribution.md#L85) | Layout / notice boilerplate | — | — | — | layout/text |
| [4.trigger](../LICENSE#L329-L332) | [distribution](../formal/book/clauses/distribution.md#L89) | Human-supplied fact / review | — | — | You, License, Covered Software | [input/review](../formal/Distribution.lean) |
| [4(a)](../LICENSE#L332-L333) | [distribution](../formal/book/clauses/distribution.md#L95) | Human-supplied fact / review | — | — | License | [input/review](../formal/Distribution.lean) |
| [4(b)](../LICENSE#L333-L342) | [distribution](../formal/book/clauses/distribution.md#L99) | Lean-verified logic | impossibility_nda | 11.3(g) | Covered Software, License | [input/review](../formal/Distribution.lean) |
| [5](../LICENSE#L343-L345) | [distribution](../formal/book/clauses/distribution.md#L110) | Layout / notice boilerplate | — | — | — | layout/text |
| [5.1](../LICENSE#L346-L350) | [distribution](../formal/book/clauses/distribution.md#L114) | Human-supplied fact / review | — | — | License, You, Contributor, Your | [input/review](../formal/Remedies.lean) |
| [5.1(a)](../LICENSE#L350-L352) | [distribution](../formal/book/clauses/distribution.md#L121) | Lean-verified logic | notice | — | Contributor, You | [input/review](../formal/Remedies.lean) |
| [5.1(b)](../LICENSE#L352-L360) | [distribution](../formal/book/clauses/distribution.md#L126) | Lean-verified logic | cure, repeat_writing | 11.3(f) | Contributor, You, Your | [input/review](../formal/Remedies.lean) |
| [5.2](../LICENSE#L361-L367) | [distribution](../formal/book/clauses/distribution.md#L136) | Lean-verified logic | patent_defenses, patent_scope_term | 2.1 | You, Contributor Version, Contributor, Covered Software, License | [projection](../formal/Remedies.lean) |
| [5.3](../LICENSE#L368-L372) | [distribution](../formal/book/clauses/distribution.md#L144) | Lean-verified logic | survival | 5.1, 5.2 | You, Your, License | [projection](../formal/Remedies.lean) |
| [6](../LICENSE#L373-L391) | [general](../formal/book/clauses/general.md#L3) | Attorney-reviewed prose | — | — | Covered Software, License, You, Contributor | [prose](../formal/book/PROOFS.md) |
| [7](../LICENSE#L392-L414) | [general](../formal/book/clauses/general.md#L23) | Attorney-reviewed prose | — | — | Contributor, Covered Software, You | [prose](../formal/book/PROOFS.md) |
| [8](../LICENSE#L415-L417) | [general](../formal/book/clauses/general.md#L47) | Layout / notice boilerplate | — | — | — | layout/text |
| [8.venue](../LICENSE#L418-L424) | [general](../formal/book/clauses/general.md#L51) | Attorney-reviewed prose | — | — | License | [prose](../formal/book/PROOFS.md) |
| [9](../LICENSE#L425-L427) | [general](../formal/book/clauses/general.md#L59) | Layout / notice boilerplate | — | — | — | layout/text |
| [9.agreement](../LICENSE#L428-L438) | [general](../formal/book/clauses/general.md#L63) | Attorney-reviewed prose | — | A, B, C, 11.7(a) | License, Contributor | [prose](../formal/book/PROOFS.md) |
| [10](../LICENSE#L439-L441) | [general](../formal/book/clauses/general.md#L75) | Layout / notice boilerplate | — | — | License | layout/text |
| [10.1](../LICENSE#L442-L443) | [general](../formal/book/clauses/general.md#L79) | Layout / notice boilerplate | — | — | — | layout/text |
| [10.1.canonical](../LICENSE#L444-L452) | [general](../formal/book/clauses/general.md#L82) | Model projection | — | — | License, Contributor, Covered Software | [projection](../formal/Grants.lean) |
| [10.2](../LICENSE#L453-L454) | [general](../formal/book/clauses/general.md#L92) | Layout / notice boilerplate | — | — | — | layout/text |
| [10.2.versions](../LICENSE#L455-L464) | [general](../formal/book/clauses/general.md#L95) | Lean-verified logic | omitted | A, 10.1 | Contributor, Covered Software, You | [projection](../formal/Grants.lean) |
| [10.3](../LICENSE#L465-L466) | [general](../formal/book/clauses/general.md#L106) | Layout / notice boilerplate | — | — | — | layout/text |
| [10.3.text](../LICENSE#L467-L475) | [general](../formal/book/clauses/general.md#L109) | Attorney-reviewed prose | — | 10.1 | License | [prose](../formal/Grants.lean) |
| [10.4](../LICENSE#L476-L478) | [general](../formal/book/clauses/general.md#L119) | Layout / notice boilerplate | — | — | Source Code Form, Incompatible With Secondary Licenses | layout/text |
| [10.4.incompatible](../LICENSE#L479-L482) | [general](../formal/book/clauses/general.md#L123) | Lean-verified logic | incompat_attach | B | You, Source Code Form, Incompatible With Secondary Licenses, License | [projection](../formal/Grants.lean) |
| [11](../LICENSE#L483-L485) | [reciprocity](../formal/book/clauses/reciprocity.md#L3) | Layout / notice boilerplate | — | — | — | layout/text |
| [11.1](../LICENSE#L486-L487) | [reciprocity](../formal/book/clauses/reciprocity.md#L7) | Layout / notice boilerplate | — | — | — | layout/text |
| [11.1.terms](../LICENSE#L488-L490) | [reciprocity](../formal/book/clauses/reciprocity.md#L10) | Model projection | — | 11, 1 | — | [projection](../formal/Reciprocity.lean) |
| [11.1.upstream](../LICENSE#L491-L497) | [reciprocity](../formal/book/clauses/reciprocity.md#L14) | Model projection | — | A | Upstream Repository, Contributor, Covered Software | [projection](../formal/Reciprocity.lean) |
| [11.1.official](../LICENSE#L498-L504) | [reciprocity](../formal/book/clauses/reciprocity.md#L22) | Model projection | — | A | Official Reporting Location, Contributor, Modifications, Upstream Repository | [projection](../formal/Reciprocity.lean) |
| [11.1.modified](../LICENSE#L505-L511) | [reciprocity](../formal/book/clauses/reciprocity.md#L30) | Model projection | — | 1.10, 11.3 | Modified Covered Software, Covered Software, Modifications, Larger Work | [projection](../formal/Reciprocity.lean) |
| [11.1.source](../LICENSE#L512-L522) | [reciprocity](../formal/book/clauses/reciprocity.md#L38) | Model projection | — | — | Compliance Source, Source Code Form, Modified Covered Software, Larger Work, You, Covered Software | [projection](../formal/Reciprocity.lean) |
| [11.1.material](../LICENSE#L523-L530) | [reciprocity](../formal/book/clauses/reciprocity.md#L50) | Human-supplied fact / review | — | — | Materially Enables, Modified Covered Software | [input/review](../formal/Reciprocity.lean) |
| [11.1.event](../LICENSE#L531-L535) | [reciprocity](../formal/book/clauses/reciprocity.md#L59) | Model projection | — | — | Monetization Event, You, Your, Modified Covered Software | [projection](../formal/Reciprocity.lean) |
| [11.1(a)](../LICENSE#L536-L539) | [reciprocity](../formal/book/clauses/reciprocity.md#L65) | Model projection | — | — | — | [projection](../formal/Reciprocity.lean) |
| [11.1(b)](../LICENSE#L540-L543) | [reciprocity](../formal/book/clauses/reciprocity.md#L70) | Lean-verified logic | service_material | — | Materially Enables | [projection](../formal/Reciprocity.lean) |
| [11.1(c)](../LICENSE#L544-L547) | [reciprocity](../formal/book/clauses/reciprocity.md#L75) | Lean-verified logic | internal_material | — | Materially Enables | [projection](../formal/Reciprocity.lean) |
| [11.1(d)](../LICENSE#L548-L550) | [reciprocity](../formal/book/clauses/reciprocity.md#L80) | Lean-verified logic | funding_material | — | Materially Enables | [projection](../formal/Reciprocity.lean) |
| [11.1.exclusions](../LICENSE#L551-L553) | [reciprocity](../formal/book/clauses/reciprocity.md#L84) | Lean-verified logic | exclusions_polarity | — | Monetization Event | [input/review](../formal/Reciprocity.lean) |
| [11.1(i)](../LICENSE#L554-L556) | [reciprocity](../formal/book/clauses/reciprocity.md#L88) | Human-supplied fact / review | — | — | — | [input/review](../formal/Reciprocity.lean) |
| [11.1(ii)](../LICENSE#L557-L565) | [reciprocity](../formal/book/clauses/reciprocity.md#L92) | Human-supplied fact / review | — | — | Modified Covered Software, Materially Enables | [input/review](../formal/Reciprocity.lean) |
| [11.1(iii)](../LICENSE#L566-L568) | [reciprocity](../formal/book/clauses/reciprocity.md#L102) | Human-supplied fact / review | — | — | — | [input/review](../formal/Reciprocity.lean) |
| [11.1.transfers](../LICENSE#L569-L576) | [reciprocity](../formal/book/clauses/reciprocity.md#L106) | Human-supplied fact / review | — | 1.14, 11.3, 3.1, 3.2 | You, Your, Monetization Event, Modifications | [input/review](../formal/Reciprocity.lean) |
| [11.1.public](../LICENSE#L577-L582) | [reciprocity](../formal/book/clauses/reciprocity.md#L115) | Model projection | — | — | Publicly Available | [projection](../formal/Reciprocity.lean) |
| [11.2](../LICENSE#L583-L584) | [reciprocity](../formal/book/clauses/reciprocity.md#L122) | Layout / notice boilerplate | — | — | Larger Work | layout/text |
| [11.2.boundary](../LICENSE#L585-L596) | [reciprocity](../formal/book/clauses/reciprocity.md#L125) | Human-supplied fact / review | — | 1.10(b), 1.4 | Covered Software, Larger Work, License, Modifications, Executable Form | [input/review](../formal/Reciprocity.lean) |
| [11.3](../LICENSE#L597-L598) | [reciprocity](../formal/book/clauses/reciprocity.md#L138) | Layout / notice boilerplate | — | — | — | layout/text |
| [11.3(a)](../LICENSE#L599-L611) | [reciprocity](../formal/book/clauses/reciprocity.md#L141) | Lean-verified logic | cond_polarity, boundary, choice, route | 11.3(c), 11.3(f) | You, Modified Covered Software, Monetization Event, Your, Compliance Source, Publicly Available | [input/review](../formal/Reciprocity.lean) |
| [11.3(b)](../LICENSE#L612-L619) | [reciprocity](../formal/book/clauses/reciprocity.md#L155) | Model projection | — | 11.3(c) | You, Modified Covered Software, Publicly Available, Monetization Event, Compliance Source | [projection](../formal/Reciprocity.lean) |
| [11.3(c)](../LICENSE#L620-L623) | [reciprocity](../formal/book/clauses/reciprocity.md#L164) | Model projection | — | — | Upstream Repository, Official Reporting Location, You | [projection](../formal/Reciprocity.lean) |
| [11.3(c)(i)](../LICENSE#L624-L628) | [reciprocity](../formal/book/clauses/reciprocity.md#L169) | Model projection | — | — | Upstream Repository, Compliance Source | [projection](../formal/Reciprocity.lean) |
| [11.3(c)(ii)](../LICENSE#L629-L632) | [reciprocity](../formal/book/clauses/reciprocity.md#L175) | Lean-verified logic | fork | — | Compliance Source, Publicly Available, Upstream Repository | [projection](../formal/Reciprocity.lean) |
| [11.3(c)(iii)](../LICENSE#L633-L638) | [reciprocity](../formal/book/clauses/reciprocity.md#L180) | Lean-verified logic | patch_desc | — | Official Reporting Location, Modifications, Compliance Source | [projection](../formal/Reciprocity.lean) |
| [11.3(c).fallback](../LICENSE#L639-L643) | [reciprocity](../formal/book/clauses/reciprocity.md#L187) | Lean-verified logic | fallback_guard | — | Upstream Repository, Official Reporting Location, You, Publicly Available | [projection](../formal/Reciprocity.lean) |
| [11.3(d)](../LICENSE#L644-L654) | [reciprocity](../formal/book/clauses/reciprocity.md#L193) | Lean-verified logic | withdraw_prohibit | — | You, Compliance Source, Publicly Available, Modifications, Upstream Repository | [input/review](../formal/Reciprocity.lean) |
| [11.3(e)](../LICENSE#L655-L667) | [reciprocity](../formal/book/clauses/reciprocity.md#L205) | Lean-verified logic | interference | 11.3(c) | You, Publicly Available, Your, Upstream Repository, Official Reporting Location | [input/review](../formal/Reciprocity.lean) |
| [11.3(f)](../LICENSE#L668-L674) | [reciprocity](../formal/book/clauses/reciprocity.md#L219) | Model projection | — | 5.1 | Monetization Event | [projection](../formal/Reciprocity.lean) |
| [11.3(g)](../LICENSE#L675-L680) | [reciprocity](../formal/book/clauses/reciprocity.md#L227) | Lean-verified logic | holders, delegated | — | License | [input/review](../formal/Reciprocity.lean) |
| [11.3(h)](../LICENSE#L681-L689) | [reciprocity](../formal/book/clauses/reciprocity.md#L233) | Model projection | — | 3.1, 3.2, 11.3(c)(i), 3.2(a) | Your, Modified Covered Software, Source Code Form, You | [projection](../formal/Reciprocity.lean) |
| [11.4](../LICENSE#L690-L691) | [supplement](../formal/book/clauses/supplement.md#L3) | Layout / notice boilerplate | — | — | — | layout/text |
| [11.4.earlier](../LICENSE#L692-L697) | [supplement](../formal/book/clauses/supplement.md#L6) | Model projection | — | — | Covered Software, License | [projection](../formal/Grants.lean) |
| [11.5](../LICENSE#L698-L699) | [supplement](../formal/book/clauses/supplement.md#L13) | Layout / notice boilerplate | — | — | — | layout/text |
| [11.5.marks](../LICENSE#L700-L702) | [supplement](../formal/book/clauses/supplement.md#L16) | Attorney-reviewed prose | — | — | License, Contributor | [prose](../formal/Reciprocity.lean) |
| [11.5(a)](../LICENSE#L702-L703) | [supplement](../formal/book/clauses/supplement.md#L21) | Attorney-reviewed prose | — | 3.4, A | — | [prose](../formal/Reciprocity.lean) |
| [11.5(b)](../LICENSE#L703-L711) | [supplement](../formal/book/clauses/supplement.md#L25) | Attorney-reviewed prose | — | 11.3 | Covered Software, License | [prose](../formal/Reciprocity.lean) |
| [11.6](../LICENSE#L712-L713) | [supplement](../formal/book/clauses/supplement.md#L35) | Layout / notice boilerplate | — | — | Secondary License | layout/text |
| [11.6.election](../LICENSE#L714-L724) | [supplement](../formal/book/clauses/supplement.md#L38) | Lean-verified logic | election | B, 3.3 | Covered Software, Secondary License, Contributor, License | [input/review](../formal/Reciprocity.lean) |
| [11.7](../LICENSE#L725-L726) | [supplement](../formal/book/clauses/supplement.md#L50) | Layout / notice boilerplate | — | — | — | layout/text |
| [11.7(a)](../LICENSE#L727-L735) | [supplement](../formal/book/clauses/supplement.md#L53) | Lean-verified logic | inclusion | C, 3.2, 11.3, 2.7 | License, Contributor, Covered Software, You, Source Code Form | [projection](../formal/Notice.lean) |
| [11.7(b)](../LICENSE#L736-L743) | [supplement](../formal/book/clauses/supplement.md#L63) | Lean-verified logic | agent | C, 11.7(a) | Contributor, License | [projection](../formal/Notice.lean) |
| [11.7(c)](../LICENSE#L744-L749) | [supplement](../formal/book/clauses/supplement.md#L72) | Model projection | — | C, 11.1, A | Upstream Repository | [projection](../formal/Notice.lean) |
| [A](../LICENSE#L750-L752) | [exhibits](../formal/book/clauses/exhibits.md#L3) | Model projection | — | — | Source Code Form, License | [projection](../formal/Grants.lean) |
| [A.text](../LICENSE#L753-L756) | [exhibits](../formal/book/clauses/exhibits.md#L7) | Model projection | — | — | Source Code Form, License, You | [projection](../formal/Grants.lean) |
| [A.location](../LICENSE#L757-L762) | [exhibits](../formal/book/clauses/exhibits.md#L12) | Model projection | — | 1.4 | You, License | [projection](../formal/Grants.lean) |
| [A.accuracy](../LICENSE#L763-L763) | [exhibits](../formal/book/clauses/exhibits.md#L19) | Model projection | — | — | You | [projection](../formal/Grants.lean) |
| [A.selection](../LICENSE#L764-L766) | [exhibits](../formal/book/clauses/exhibits.md#L22) | Model projection | — | — | Contributor | [projection](../formal/Grants.lean) |
| [A.only](../LICENSE#L767-L768) | [exhibits](../formal/book/clauses/exhibits.md#L26) | Model projection | — | — | License | [projection](../formal/Grants.lean) |
| [A.or](../LICENSE#L769-L770) | [exhibits](../formal/book/clauses/exhibits.md#L29) | Model projection | — | — | — | [projection](../formal/Grants.lean) |
| [A.later](../LICENSE#L771-L772) | [exhibits](../formal/book/clauses/exhibits.md#L32) | Model projection | — | — | License | [projection](../formal/Grants.lean) |
| [A.repository](../LICENSE#L773-L774) | [exhibits](../formal/book/clauses/exhibits.md#L35) | Model projection | — | — | Upstream Repository | [projection](../formal/Grants.lean) |
| [A.reporting](../LICENSE#L775-L776) | [exhibits](../formal/book/clauses/exhibits.md#L38) | Model projection | — | — | Official Reporting Location | [projection](../formal/Grants.lean) |
| [A.default](../LICENSE#L777-L780) | [exhibits](../formal/book/clauses/exhibits.md#L41) | Model projection | — | 10.2 | License | [projection](../formal/Grants.lean) |
| [B](../LICENSE#L781-L783) | [exhibits](../formal/book/clauses/exhibits.md#L46) | Model projection | — | — | Incompatible With Secondary Licenses | [projection](../formal/Grants.lean) |
| [B.text](../LICENSE#L784-L786) | [exhibits](../formal/book/clauses/exhibits.md#L50) | Model projection | — | — | Source Code Form, Incompatible With Secondary Licenses, License | [projection](../formal/Grants.lean) |
| [C](../LICENSE#L787-L789) | [exhibits](../formal/book/clauses/exhibits.md#L54) | Model projection | — | — | — | [projection](../formal/Notice.lean) |
| [C.title](../LICENSE#L790-L791) | [exhibits](../formal/book/clauses/exhibits.md#L58) | Model projection | — | — | — | [projection](../formal/Notice.lean) |
| [C.include](../LICENSE#L792-L794) | [exhibits](../formal/book/clauses/exhibits.md#L61) | Model projection | — | 11.7(a) | License, Covered Software | [projection](../formal/Notice.lean) |
| [C.confirm](../LICENSE#L795-L799) | [exhibits](../formal/book/clauses/exhibits.md#L65) | Lean-verified logic | agent_confirm | — | — | [projection](../formal/Notice.lean) |
| [C.tasks](../LICENSE#L800-L801) | [exhibits](../formal/book/clauses/exhibits.md#L71) | Model projection | — | — | Modified Covered Software | [projection](../formal/Notice.lean) |
| [C.1](../LICENSE#L802-L802) | [exhibits](../formal/book/clauses/exhibits.md#L74) | Model projection | — | — | — | [projection](../formal/Notice.lean) |
| [C.2](../LICENSE#L803-L803) | [exhibits](../formal/book/clauses/exhibits.md#L77) | Model projection | — | — | License | [projection](../formal/Notice.lean) |
| [C.3](../LICENSE#L804-L806) | [exhibits](../formal/book/clauses/exhibits.md#L80) | Model projection | — | 11.3(c) | Compliance Source, Upstream Repository, Official Reporting Location | [projection](../formal/Notice.lean) |
| [C.4](../LICENSE#L807-L808) | [exhibits](../formal/book/clauses/exhibits.md#L85) | Model projection | — | 11.3 | Monetization Event | [projection](../formal/Notice.lean) |
| [C.5](../LICENSE#L809-L812) | [exhibits](../formal/book/clauses/exhibits.md#L89) | Lean-verified logic | agent_secrets | — | Larger Work | [projection](../formal/Notice.lean) |
| [C.scope](../LICENSE#L813-L816) | [exhibits](../formal/book/clauses/exhibits.md#L94) | Model projection | — | — | Covered Software, Modifications, Larger Work | [projection](../formal/Notice.lean) |
| [C.conflicts](../LICENSE#L817-L820) | [exhibits](../formal/book/clauses/exhibits.md#L99) | Model projection | — | — | — | [projection](../formal/Notice.lean) |
