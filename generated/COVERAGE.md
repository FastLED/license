# RC3 generation record

**Experimental review build.** The [generated instrument](LICENSE) reproduces
the [frozen draft](https://github.com/FastLED/license/blob/6eceaa2b65dd138b94145e0eee74c25a917acc60/LICENSE)
byte for byte, including layout and the informational guide. No new license
version or adoption is implied. [Attorney review](../LEGAL-REVIEW.md) is separate.

- SHA-256 `c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67`
- 171/171 units assembled, in order, and checked against independent spans.
- 41/41 variable rule fields recovered and checked by Lean.
  See [proof scope](../formal/book/PROOFS.md) and [scenarios](../formal/book/SCENARIOS.md).
- All fixed language is compared verbatim, including the text around rule fields.
  The dash means no variable field in that unit. Text coverage is independent of
  semantic proof. See [review findings](../formal/book/AUDIT.md).
- [Clause map](../formal/coverage.md) identifies required facts, executable
  projections, prose and unresolved review questions. MPL-10.3 refers to the
  [original MPL](../MPL-2.0.txt). Guide entries are informational.

## Ordered inventory

Each row links to the exact output lines and editable multiline clause source.
[inventory.tsv](../formal/book/inventory.tsv) tracks semantic unit IDs, groups,
roles, and rule placements without hardcoded byte offsets, while
[rc3_golden.tsv](../formal/book/rc3_golden.tsv) pins per-unit RC3 digests.
Term IDs index literal uses of defined terms, including the definitions
themselves. Model scope links to the closest clause evidence. A projection
covers selected consequences, input/review identifies a fact-sensitive decision,
and prose depends on textual review. Every row passed byte comparison. None
implies attorney approval.

| Unit | Source | Role | Lean fields | References | Term IDs | Model scope |
| --- | --- | --- | --- | --- | --- | --- |
| [logo](LICENSE#L1-L30) | [grants](../formal/book/clauses/grants.md#L3) | front | — | — | — | layout/text |
| [title](LICENSE#L31-L33) | [grants](../formal/book/clauses/grants.md#L34) | front | — | — | 1.8 | layout/text |
| [origin](LICENSE#L34-L41) | [grants](../formal/book/clauses/grants.md#L38) | front | — | A, B, C, MPL-10.3, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 | 1.8 | layout/text |
| [inclusion](LICENSE#L42-L44) | [grants](../formal/book/clauses/grants.md#L47) | front | — | C, 11.7 | 1.8 | layout/text |
| [authority](LICENSE#L45-L50) | [grants](../formal/book/clauses/grants.md#L51) | front | — | A | 1.8 | layout/text |
| [spdx](LICENSE#L51-L52) | [grants](../formal/book/clauses/grants.md#L58) | front | — | — | — | layout/text |
| [identifier](LICENSE#L53-L54) | [grants](../formal/book/clauses/grants.md#L61) | front | — | — | — | layout/text |
| [status](LICENSE#L55-L58) | [grants](../formal/book/clauses/grants.md#L64) | front | — | — | — | layout/text |
| [guide](LICENSE#L59-L61) | [grants](../formal/book/clauses/grants.md#L69) | guide | — | — | — | informational |
| [guide.priority](LICENSE#L62-L65) | [grants](../formal/book/clauses/grants.md#L73) | guide | — | A, B, C, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 | — | informational |
| [guide.fee](LICENSE#L66-L68) | [grants](../formal/book/clauses/grants.md#L78) | guide | — | — | 1.8, 1.14 | informational |
| [guide.scope](LICENSE#L69-L71) | [grants](../formal/book/clauses/grants.md#L82) | guide | — | 11.3 | 1.4, 11.1.modified | informational |
| [guide.return](LICENSE#L72-L78) | [grants](../formal/book/clauses/grants.md#L86) | guide | — | 11.3 | 1.14, 11.1.modified, 11.1.event, 11.1.source | informational |
| [guide.education](LICENSE#L79-L84) | [grants](../formal/book/clauses/grants.md#L94) | guide | — | 11.1 | 11.1.modified | informational |
| [guide.secondary](LICENSE#L85-L90) | [grants](../formal/book/clauses/grants.md#L101) | guide | — | B, 3.3 | 1.4, 1.12, 1.8 | informational |
| [guide.permission](LICENSE#L91-L95) | [grants](../formal/book/clauses/grants.md#L108) | guide | — | — | 1.8 | informational |
| [guide.routes](LICENSE#L96-L98) | [grants](../formal/book/clauses/grants.md#L114) | guide | — | — | 11.1.upstream, 11.1.official | informational |
| [guide.fork](LICENSE#L99-L99) | [grants](../formal/book/clauses/grants.md#L118) | guide | — | — | 11.1.upstream | informational |
| [guide.change](LICENSE#L100-L100) | [grants](../formal/book/clauses/grants.md#L121) | guide | — | — | 1.14, 1.4 | informational |
| [guide.submit](LICENSE#L101-L103) | [grants](../formal/book/clauses/grants.md#L124) | guide | — | — | 11.1.event | informational |
| [1](LICENSE#L104-L106) | [grants](../formal/book/clauses/grants.md#L128) | title | — | — | — | layout/text |
| [1.1](LICENSE#L107-L110) | [grants](../formal/book/clauses/grants.md#L132) | definition | — | — | 1.1, 1.4 | [projection](../formal/coverage.md#L22) |
| [1.2](LICENSE#L111-L114) | [grants](../formal/book/clauses/grants.md#L137) | definition | — | — | 1.2, 1.3, 1.1 | [projection](../formal/coverage.md#L23) |
| [1.3](LICENSE#L115-L117) | [grants](../formal/book/clauses/grants.md#L142) | definition | — | — | 1.3, 1.4, 1.1 | [projection](../formal/coverage.md#L24) |
| [1.4](LICENSE#L118-L125) | [grants](../formal/book/clauses/grants.md#L146) | definition | — | A | 1.4, 1.13, 1.1, 1.6, 1.10, 1.8 | [projection](../formal/coverage.md#L25) |
| [1.5](LICENSE#L126-L129) | [grants](../formal/book/clauses/grants.md#L155) | definition | — | B | 1.5, 1.1, 1.4 | [projection](../formal/coverage.md#L26) |
| [1.6](LICENSE#L130-L132) | [grants](../formal/book/clauses/grants.md#L160) | definition | — | — | 1.6, 1.13 | [projection](../formal/coverage.md#L27) |
| [1.7](LICENSE#L133-L136) | [grants](../formal/book/clauses/grants.md#L164) | definition | — | — | 1.7, 1.4 | [projection](../formal/coverage.md#L28) |
| [1.8](LICENSE#L137-L140) | [grants](../formal/book/clauses/grants.md#L169) | definition | — | A, B, C, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 | 1.8 | [prose](../formal/coverage.md#L29) |
| [1.9](LICENSE#L141-L145) | [grants](../formal/book/clauses/grants.md#L174) | definition | — | — | 1.9, 1.8 | [projection](../formal/coverage.md#L30) |
| [1.10](LICENSE#L146-L148) | [grants](../formal/book/clauses/grants.md#L180) | definition | — | — | 1.10 | [projection](../formal/coverage.md#L31) |
| [1.10(a)](LICENSE#L149-L152) | [grants](../formal/book/clauses/grants.md#L184) | definition | — | — | 1.13, 1.4 | [projection](../formal/coverage.md#L31) |
| [1.10(b)](LICENSE#L153-L155) | [grants](../formal/book/clauses/grants.md#L189) | definition | — | — | 1.13, 1.4 | [projection](../formal/coverage.md#L31) |
| [1.11](LICENSE#L156-L163) | [grants](../formal/book/clauses/grants.md#L193) | definition | — | — | 1.11, 1.1, 1.9, 1.8, 1.3, 1.2 | [projection](../formal/coverage.md#L32) |
| [1.12](LICENSE#L164-L169) | [grants](../formal/book/clauses/grants.md#L202) | definition | — | — | 1.12, 1.8 | [projection](../formal/coverage.md#L33) |
| [1.13](LICENSE#L170-L172) | [grants](../formal/book/clauses/grants.md#L209) | definition | — | — | 1.13 | [projection](../formal/coverage.md#L34) |
| [1.14](LICENSE#L173-L177) | [grants](../formal/book/clauses/grants.md#L213) | definition | — | — | 1.14, 1.8 | [projection](../formal/coverage.md#L35) |
| [1.14(a)](LICENSE#L177-L179) | [grants](../formal/book/clauses/grants.md#L220) | definition | — | — | — | [projection](../formal/coverage.md#L35) |
| [1.14(b)](LICENSE#L179-L182) | [grants](../formal/book/clauses/grants.md#L225) | definition | control, ownership | — | — | [projection](../formal/coverage.md#L35) |
| [2](LICENSE#L183-L185) | [grants](../formal/book/clauses/grants.md#L230) | title | — | — | 1.8 | layout/text |
| [2.1](LICENSE#L186-L187) | [grants](../formal/book/clauses/grants.md#L234) | title | — | — | — | layout/text |
| [2.1.grant](LICENSE#L188-L190) | [grants](../formal/book/clauses/grants.md#L237) | term | — | — | 1.1, 1.14 | [projection](../formal/coverage.md#L36) |
| [2.1(a)](LICENSE#L191-L196) | [grants](../formal/book/clauses/grants.md#L241) | term | — | — | 1.9, 1.1, 1.3, 1.10, 1.7 | [projection](../formal/coverage.md#L36) |
| [2.1(b)](LICENSE#L197-L200) | [grants](../formal/book/clauses/grants.md#L248) | term | — | — | 1.11, 1.1, 1.3, 1.2 | [projection](../formal/coverage.md#L36) |
| [2.2](LICENSE#L201-L202) | [grants](../formal/book/clauses/grants.md#L253) | title | — | — | — | layout/text |
| [2.2.date](LICENSE#L203-L206) | [grants](../formal/book/clauses/grants.md#L256) | term | grant | 2.1 | 1.3, 1.1 | [projection](../formal/coverage.md#L37) |
| [2.3](LICENSE#L207-L208) | [grants](../formal/book/clauses/grants.md#L261) | title | — | — | — | layout/text |
| [2.3.limits](LICENSE#L209-L214) | [grants](../formal/book/clauses/grants.md#L264) | term | — | 2, 2.1(b) | 1.8, 1.4, 1.1 | [projection](../formal/coverage.md#L38) |
| [2.3(a)](LICENSE#L215-L217) | [grants](../formal/book/clauses/grants.md#L271) | term | patent_removed | — | 1.1, 1.4 | [projection](../formal/coverage.md#L38) |
| [2.3(b)](LICENSE#L218-L218) | [grants](../formal/book/clauses/grants.md#L275) | term | — | — | — | [projection](../formal/coverage.md#L38) |
| [2.3(b)(i)](LICENSE#L218-L219) | [grants](../formal/book/clauses/grants.md#L278) | term | — | — | 1.14, 1.4 | [projection](../formal/coverage.md#L38) |
| [2.3(b)(ii)](LICENSE#L219-L222) | [grants](../formal/book/clauses/grants.md#L282) | term | patent_combo | — | 1.3, 1.2 | [projection](../formal/coverage.md#L38) |
| [2.3(c)](LICENSE#L223-L225) | [grants](../formal/book/clauses/grants.md#L287) | term | patent_absent | — | 1.11, 1.4, 1.3 | [projection](../formal/coverage.md#L38) |
| [2.3.marks](LICENSE#L226-L230) | [grants](../formal/book/clauses/grants.md#L291) | term | — | 3.4, 11.5 | 1.8, 1.1 | [projection](../formal/coverage.md#L38) |
| [2.4](LICENSE#L231-L232) | [grants](../formal/book/clauses/grants.md#L297) | title | — | — | 1.8 | layout/text |
| [2.4.scope](LICENSE#L233-L237) | [grants](../formal/book/clauses/grants.md#L300) | term | — | 10.2 | 1.1, 1.14, 1.4, 1.8 | [projection](../formal/coverage.md#L39) |
| [2.5](LICENSE#L238-L239) | [grants](../formal/book/clauses/grants.md#L306) | title | — | — | — | layout/text |
| [2.5.belief](LICENSE#L240-L243) | [grants](../formal/book/clauses/grants.md#L309) | prose | — | — | 1.1, 1.3, 1.8 | [prose](../formal/coverage.md#L40) |
| [2.6](LICENSE#L244-L245) | [grants](../formal/book/clauses/grants.md#L314) | title | — | — | — | layout/text |
| [2.6.rights](LICENSE#L246-L249) | [grants](../formal/book/clauses/grants.md#L317) | term | — | — | 1.8, 1.14 | [projection](../formal/coverage.md#L41) |
| [2.7](LICENSE#L250-L251) | [grants](../formal/book/clauses/grants.md#L322) | title | — | — | — | layout/text |
| [2.7.conditions](LICENSE#L252-L256) | [grants](../formal/book/clauses/grants.md#L325) | term | track | 3.1, 3.2, 3.3, 3.4, 2.1, 11.3, 11.7(a), 2.1(a), 2.1(b) | — | [input/review](../formal/coverage.md#L42) |
| [3](LICENSE#L257-L259) | [distribution](../formal/book/clauses/distribution.md#L3) | title | — | — | — | layout/text |
| [3.1](LICENSE#L260-L261) | [distribution](../formal/book/clauses/distribution.md#L7) | title | — | — | — | layout/text |
| [3.1.source](LICENSE#L262-L270) | [distribution](../formal/book/clauses/distribution.md#L10) | term | source_restrict | 11 | 1.4, 1.13, 1.10, 1.14, 1.8 | [projection](../formal/coverage.md#L43) |
| [3.2](LICENSE#L271-L272) | [distribution](../formal/book/clauses/distribution.md#L20) | title | — | — | 1.6 | layout/text |
| [3.2.trigger](LICENSE#L273-L274) | [distribution](../formal/book/clauses/distribution.md#L23) | term | — | — | 1.14, 1.4, 1.6 | [projection](../formal/coverage.md#L44) |
| [3.2(a)](LICENSE#L275-L280) | [distribution](../formal/book/clauses/distribution.md#L26) | term | source, charge | 3.1 | 1.4, 1.13, 1.14, 1.6 | [projection](../formal/coverage.md#L44) |
| [3.2(b)](LICENSE#L281-L285) | [distribution](../formal/book/clauses/distribution.md#L33) | term | exec_rights | — | 1.14, 1.6, 1.8, 1.13 | [projection](../formal/coverage.md#L44) |
| [3.3](LICENSE#L286-L287) | [distribution](../formal/book/clauses/distribution.md#L39) | title | — | — | 1.7 | layout/text |
| [3.3.larger](LICENSE#L288-L298) | [distribution](../formal/book/clauses/distribution.md#L42) | term | — | 11.6 | 1.14, 1.7, 1.8, 1.4, 1.12, 1.5 | [projection](../formal/coverage.md#L45) |
| [3.4](LICENSE#L299-L300) | [distribution](../formal/book/clauses/distribution.md#L54) | title | — | — | — | layout/text |
| [3.4.notices](LICENSE#L301-L309) | [distribution](../formal/book/clauses/distribution.md#L57) | term | notice_alter | 11.7(a) | 1.14, 1.13, 1.4 | [projection](../formal/coverage.md#L46) |
| [3.5](LICENSE#L310-L311) | [distribution](../formal/book/clauses/distribution.md#L67) | title | — | — | — | layout/text |
| [3.5.terms](LICENSE#L312-L325) | [distribution](../formal/book/clauses/distribution.md#L70) | term | — | 3.5, 11 | 1.14, 1.4, 1.1, 1.8 | [projection](../formal/coverage.md#L47) |
| [4](LICENSE#L326-L328) | [distribution](../formal/book/clauses/distribution.md#L85) | title | — | — | — | layout/text |
| [4.trigger](LICENSE#L329-L332) | [distribution](../formal/book/clauses/distribution.md#L89) | term | — | — | 1.14, 1.8, 1.4 | [input/review](../formal/coverage.md#L48) |
| [4(a)](LICENSE#L332-L333) | [distribution](../formal/book/clauses/distribution.md#L95) | term | — | — | 1.8 | [input/review](../formal/coverage.md#L48) |
| [4(b)](LICENSE#L333-L342) | [distribution](../formal/book/clauses/distribution.md#L99) | term | impossibility_nda | 11.3(g) | 1.4, 1.8 | [input/review](../formal/coverage.md#L48) |
| [5](LICENSE#L343-L345) | [distribution](../formal/book/clauses/distribution.md#L110) | title | — | — | — | layout/text |
| [5.1](LICENSE#L346-L350) | [distribution](../formal/book/clauses/distribution.md#L114) | term | — | — | 1.8, 1.14, 1.1 | [input/review](../formal/coverage.md#L49) |
| [5.1(a)](LICENSE#L350-L352) | [distribution](../formal/book/clauses/distribution.md#L121) | term | notice | — | 1.1, 1.14 | [input/review](../formal/coverage.md#L49) |
| [5.1(b)](LICENSE#L352-L360) | [distribution](../formal/book/clauses/distribution.md#L126) | term | cure, repeat_writing | 11.3(f) | 1.1, 1.14 | [input/review](../formal/coverage.md#L49) |
| [5.2](LICENSE#L361-L367) | [distribution](../formal/book/clauses/distribution.md#L136) | term | patent_defenses, patent_scope_term | 2.1 | 1.14, 1.2, 1.1, 1.4, 1.8 | [projection](../formal/coverage.md#L50) |
| [5.3](LICENSE#L368-L372) | [distribution](../formal/book/clauses/distribution.md#L144) | term | survival | 5.1, 5.2 | 1.14, 1.8 | [projection](../formal/coverage.md#L51) |
| [6](LICENSE#L373-L391) | [general](../formal/book/clauses/general.md#L3) | prose | — | — | 1.4, 1.8, 1.14, 1.1 | [prose](../formal/coverage.md#L52) |
| [7](LICENSE#L392-L414) | [general](../formal/book/clauses/general.md#L23) | prose | — | — | 1.1, 1.4, 1.14 | [prose](../formal/coverage.md#L53) |
| [8](LICENSE#L415-L417) | [general](../formal/book/clauses/general.md#L47) | title | — | — | — | layout/text |
| [8.venue](LICENSE#L418-L424) | [general](../formal/book/clauses/general.md#L51) | prose | — | — | 1.8 | [prose](../formal/coverage.md#L54) |
| [9](LICENSE#L425-L427) | [general](../formal/book/clauses/general.md#L59) | title | — | — | — | layout/text |
| [9.agreement](LICENSE#L428-L438) | [general](../formal/book/clauses/general.md#L63) | prose | — | A, B, C, 11.7(a) | 1.8, 1.1 | [projection](../formal/coverage.md#L55) |
| [10](LICENSE#L439-L441) | [general](../formal/book/clauses/general.md#L75) | title | — | — | 1.8 | layout/text |
| [10.1](LICENSE#L442-L443) | [general](../formal/book/clauses/general.md#L79) | title | — | — | — | layout/text |
| [10.1.canonical](LICENSE#L444-L452) | [general](../formal/book/clauses/general.md#L82) | term | — | — | 1.8, 1.1, 1.4 | [projection](../formal/coverage.md#L56) |
| [10.2](LICENSE#L453-L454) | [general](../formal/book/clauses/general.md#L92) | title | — | — | — | layout/text |
| [10.2.versions](LICENSE#L455-L464) | [general](../formal/book/clauses/general.md#L95) | term | omitted | A, 10.1 | 1.1, 1.4, 1.14 | [projection](../formal/coverage.md#L57) |
| [10.3](LICENSE#L465-L466) | [general](../formal/book/clauses/general.md#L106) | title | — | — | — | layout/text |
| [10.3.text](LICENSE#L467-L475) | [general](../formal/book/clauses/general.md#L109) | prose | — | 10.1 | 1.8 | [prose](../formal/coverage.md#L58) |
| [10.4](LICENSE#L476-L478) | [general](../formal/book/clauses/general.md#L119) | title | — | — | 1.13, 1.5 | layout/text |
| [10.4.incompatible](LICENSE#L479-L482) | [general](../formal/book/clauses/general.md#L123) | term | incompat_attach | B | 1.14, 1.13, 1.5, 1.8 | [projection](../formal/coverage.md#L59) |
| [11](LICENSE#L483-L485) | [reciprocity](../formal/book/clauses/reciprocity.md#L3) | title | — | — | — | layout/text |
| [11.1](LICENSE#L486-L487) | [reciprocity](../formal/book/clauses/reciprocity.md#L7) | title | — | — | — | layout/text |
| [11.1.terms](LICENSE#L488-L490) | [reciprocity](../formal/book/clauses/reciprocity.md#L10) | term | — | 11, 1 | — | [input/review](../formal/coverage.md#L65) |
| [11.1.upstream](LICENSE#L491-L497) | [reciprocity](../formal/book/clauses/reciprocity.md#L14) | definition | — | A | 11.1.upstream, 1.1, 1.4 | [projection](../formal/coverage.md#L60) |
| [11.1.official](LICENSE#L498-L504) | [reciprocity](../formal/book/clauses/reciprocity.md#L22) | definition | — | A | 11.1.official, 1.1, 1.10, 11.1.upstream | [projection](../formal/coverage.md#L61) |
| [11.1.modified](LICENSE#L505-L511) | [reciprocity](../formal/book/clauses/reciprocity.md#L30) | definition | — | 1.10, 11.3 | 11.1.modified, 1.4, 1.10, 1.7 | [projection](../formal/coverage.md#L62) |
| [11.1.source](LICENSE#L512-L522) | [reciprocity](../formal/book/clauses/reciprocity.md#L38) | definition | — | — | 11.1.source, 1.13, 11.1.modified, 1.7, 1.14, 1.4 | [projection](../formal/coverage.md#L63) |
| [11.1.material](LICENSE#L523-L530) | [reciprocity](../formal/book/clauses/reciprocity.md#L50) | definition | — | — | 11.1.material, 11.1.modified | [projection](../formal/coverage.md#L64) |
| [11.1.event](LICENSE#L531-L535) | [reciprocity](../formal/book/clauses/reciprocity.md#L59) | definition | — | — | 11.1.event, 1.14, 11.1.modified | [input/review](../formal/coverage.md#L65) |
| [11.1(a)](LICENSE#L536-L539) | [reciprocity](../formal/book/clauses/reciprocity.md#L65) | definition | — | — | — | [input/review](../formal/coverage.md#L65) |
| [11.1(b)](LICENSE#L540-L543) | [reciprocity](../formal/book/clauses/reciprocity.md#L70) | definition | service_material | — | 11.1.material | [input/review](../formal/coverage.md#L65) |
| [11.1(c)](LICENSE#L544-L547) | [reciprocity](../formal/book/clauses/reciprocity.md#L75) | definition | internal_material | — | 11.1.material | [input/review](../formal/coverage.md#L65) |
| [11.1(d)](LICENSE#L548-L550) | [reciprocity](../formal/book/clauses/reciprocity.md#L80) | definition | funding_material | — | 11.1.material | [input/review](../formal/coverage.md#L65) |
| [11.1.exclusions](LICENSE#L551-L553) | [reciprocity](../formal/book/clauses/reciprocity.md#L84) | definition | exclusions_polarity | — | 11.1.event | [projection](../formal/coverage.md#L66) |
| [11.1(i)](LICENSE#L554-L556) | [reciprocity](../formal/book/clauses/reciprocity.md#L88) | definition | — | — | — | [projection](../formal/coverage.md#L66) |
| [11.1(ii)](LICENSE#L557-L565) | [reciprocity](../formal/book/clauses/reciprocity.md#L92) | definition | — | — | 11.1.modified, 11.1.material | [projection](../formal/coverage.md#L66) |
| [11.1(iii)](LICENSE#L566-L568) | [reciprocity](../formal/book/clauses/reciprocity.md#L102) | definition | — | — | — | [projection](../formal/coverage.md#L66) |
| [11.1.transfers](LICENSE#L569-L576) | [reciprocity](../formal/book/clauses/reciprocity.md#L106) | definition | — | 1.14, 11.3, 3.1, 3.2 | 1.14, 11.1.event, 1.10 | [projection](../formal/coverage.md#L66) |
| [11.1.public](LICENSE#L577-L582) | [reciprocity](../formal/book/clauses/reciprocity.md#L115) | definition | — | — | 11.1.public | [projection](../formal/coverage.md#L67) |
| [11.2](LICENSE#L583-L584) | [reciprocity](../formal/book/clauses/reciprocity.md#L122) | title | — | — | 1.7 | layout/text |
| [11.2.boundary](LICENSE#L585-L596) | [reciprocity](../formal/book/clauses/reciprocity.md#L125) | term | — | 1.10(b), 1.4 | 1.4, 1.7, 1.8, 1.10, 1.6 | [input/review](../formal/coverage.md#L68) |
| [11.3](LICENSE#L597-L598) | [reciprocity](../formal/book/clauses/reciprocity.md#L138) | title | — | — | — | layout/text |
| [11.3(a)](LICENSE#L599-L611) | [reciprocity](../formal/book/clauses/reciprocity.md#L141) | term | cond_polarity, boundary, choice, route | 11.3(c), 11.3(f) | 1.14, 11.1.modified, 11.1.event, 11.1.source, 11.1.public | [input/review](../formal/coverage.md#L69) |
| [11.3(b)](LICENSE#L612-L619) | [reciprocity](../formal/book/clauses/reciprocity.md#L155) | term | — | 11.3(c) | 1.14, 11.1.modified, 11.1.public, 11.1.event, 11.1.source | [projection](../formal/coverage.md#L70) |
| [11.3(c)](LICENSE#L620-L623) | [reciprocity](../formal/book/clauses/reciprocity.md#L164) | term | — | — | 11.1.upstream, 11.1.official, 1.14 | [projection](../formal/coverage.md#L71) |
| [11.3(c)(i)](LICENSE#L624-L628) | [reciprocity](../formal/book/clauses/reciprocity.md#L169) | term | — | — | 11.1.upstream, 11.1.source | [projection](../formal/coverage.md#L71) |
| [11.3(c)(ii)](LICENSE#L629-L632) | [reciprocity](../formal/book/clauses/reciprocity.md#L175) | term | fork | — | 11.1.source, 11.1.public, 11.1.upstream | [projection](../formal/coverage.md#L71) |
| [11.3(c)(iii)](LICENSE#L633-L638) | [reciprocity](../formal/book/clauses/reciprocity.md#L180) | term | patch_desc | — | 11.1.official, 1.10, 11.1.source | [projection](../formal/coverage.md#L71) |
| [11.3(c).fallback](LICENSE#L639-L643) | [reciprocity](../formal/book/clauses/reciprocity.md#L187) | term | fallback_guard | — | 11.1.upstream, 11.1.official, 1.14, 11.1.public | [projection](../formal/coverage.md#L71) |
| [11.3(d)](LICENSE#L644-L654) | [reciprocity](../formal/book/clauses/reciprocity.md#L193) | term | withdraw_prohibit | — | 1.14, 11.1.source, 11.1.public, 1.10, 11.1.upstream | [input/review](../formal/coverage.md#L72) |
| [11.3(e)](LICENSE#L655-L667) | [reciprocity](../formal/book/clauses/reciprocity.md#L205) | term | interference | 11.3(c) | 1.14, 11.1.public, 11.1.upstream, 11.1.official | [input/review](../formal/coverage.md#L73) |
| [11.3(f)](LICENSE#L668-L674) | [reciprocity](../formal/book/clauses/reciprocity.md#L219) | term | — | 5.1 | 11.1.event | [projection](../formal/coverage.md#L74) |
| [11.3(g)](LICENSE#L675-L680) | [reciprocity](../formal/book/clauses/reciprocity.md#L227) | term | holders, delegated | — | 1.8 | [input/review](../formal/coverage.md#L75) |
| [11.3(h)](LICENSE#L681-L689) | [reciprocity](../formal/book/clauses/reciprocity.md#L233) | term | — | 3.1, 3.2, 11.3(c)(i), 3.2(a) | 1.14, 11.1.modified, 1.13 | [projection](../formal/coverage.md#L76) |
| [11.4](LICENSE#L690-L691) | [supplement](../formal/book/clauses/supplement.md#L3) | title | — | — | — | layout/text |
| [11.4.earlier](LICENSE#L692-L697) | [supplement](../formal/book/clauses/supplement.md#L6) | term | — | — | 1.4, 1.8 | [projection](../formal/coverage.md#L77) |
| [11.5](LICENSE#L698-L699) | [supplement](../formal/book/clauses/supplement.md#L13) | title | — | — | — | layout/text |
| [11.5.marks](LICENSE#L700-L702) | [supplement](../formal/book/clauses/supplement.md#L16) | prose | — | — | 1.8, 1.1 | [prose](../formal/coverage.md#L78) |
| [11.5(a)](LICENSE#L702-L703) | [supplement](../formal/book/clauses/supplement.md#L21) | prose | — | 3.4, A | — | [prose](../formal/coverage.md#L78) |
| [11.5(b)](LICENSE#L703-L711) | [supplement](../formal/book/clauses/supplement.md#L25) | prose | — | 11.3 | 1.4, 1.8 | [prose](../formal/coverage.md#L78) |
| [11.6](LICENSE#L712-L713) | [supplement](../formal/book/clauses/supplement.md#L35) | title | — | — | 1.12 | layout/text |
| [11.6.election](LICENSE#L714-L724) | [supplement](../formal/book/clauses/supplement.md#L38) | term | election | B, 3.3 | 1.4, 1.12, 1.1, 1.8 | [input/review](../formal/coverage.md#L79) |
| [11.7](LICENSE#L725-L726) | [supplement](../formal/book/clauses/supplement.md#L50) | title | — | — | — | layout/text |
| [11.7(a)](LICENSE#L727-L735) | [supplement](../formal/book/clauses/supplement.md#L53) | term | inclusion | C, 3.2, 11.3, 2.7 | 1.8, 1.1, 1.4, 1.14, 1.13 | [projection](../formal/coverage.md#L80) |
| [11.7(b)](LICENSE#L736-L743) | [supplement](../formal/book/clauses/supplement.md#L63) | term | agent | C, 11.7(a) | 1.1, 1.8 | [projection](../formal/coverage.md#L81) |
| [11.7(c)](LICENSE#L744-L749) | [supplement](../formal/book/clauses/supplement.md#L72) | term | — | C, 11.1, A | 11.1.upstream | [projection](../formal/coverage.md#L82) |
| [A](LICENSE#L750-L752) | [exhibits](../formal/book/clauses/exhibits.md#L3) | notice | — | — | 1.13, 1.8 | [projection](../formal/coverage.md#L83) |
| [A.text](LICENSE#L753-L756) | [exhibits](../formal/book/clauses/exhibits.md#L7) | notice | — | — | 1.13, 1.8, 1.14 | [projection](../formal/coverage.md#L83) |
| [A.location](LICENSE#L757-L762) | [exhibits](../formal/book/clauses/exhibits.md#L12) | notice | — | 1.4 | 1.14, 1.8 | [projection](../formal/coverage.md#L83) |
| [A.accuracy](LICENSE#L763-L763) | [exhibits](../formal/book/clauses/exhibits.md#L19) | notice | — | — | 1.14 | [projection](../formal/coverage.md#L83) |
| [A.selection](LICENSE#L764-L766) | [exhibits](../formal/book/clauses/exhibits.md#L22) | notice | — | — | 1.1 | [projection](../formal/coverage.md#L83) |
| [A.only](LICENSE#L767-L768) | [exhibits](../formal/book/clauses/exhibits.md#L26) | notice | — | — | 1.8 | [projection](../formal/coverage.md#L83) |
| [A.or](LICENSE#L769-L770) | [exhibits](../formal/book/clauses/exhibits.md#L29) | notice | — | — | — | [projection](../formal/coverage.md#L83) |
| [A.later](LICENSE#L771-L772) | [exhibits](../formal/book/clauses/exhibits.md#L32) | notice | — | — | 1.8 | [projection](../formal/coverage.md#L83) |
| [A.repository](LICENSE#L773-L774) | [exhibits](../formal/book/clauses/exhibits.md#L35) | notice | — | — | 11.1.upstream | [projection](../formal/coverage.md#L83) |
| [A.reporting](LICENSE#L775-L776) | [exhibits](../formal/book/clauses/exhibits.md#L38) | notice | — | — | 11.1.official | [projection](../formal/coverage.md#L83) |
| [A.default](LICENSE#L777-L780) | [exhibits](../formal/book/clauses/exhibits.md#L41) | notice | — | 10.2 | 1.8 | [projection](../formal/coverage.md#L83) |
| [B](LICENSE#L781-L783) | [exhibits](../formal/book/clauses/exhibits.md#L46) | notice | — | — | 1.5 | [projection](../formal/coverage.md#L84) |
| [B.text](LICENSE#L784-L786) | [exhibits](../formal/book/clauses/exhibits.md#L50) | notice | — | — | 1.13, 1.5, 1.8 | [projection](../formal/coverage.md#L84) |
| [C](LICENSE#L787-L789) | [exhibits](../formal/book/clauses/exhibits.md#L54) | notice | — | — | — | [projection](../formal/coverage.md#L85) |
| [C.title](LICENSE#L790-L791) | [exhibits](../formal/book/clauses/exhibits.md#L58) | notice | — | — | — | [projection](../formal/coverage.md#L85) |
| [C.include](LICENSE#L792-L794) | [exhibits](../formal/book/clauses/exhibits.md#L61) | notice | — | 11.7(a) | 1.8, 1.4 | [projection](../formal/coverage.md#L85) |
| [C.confirm](LICENSE#L795-L799) | [exhibits](../formal/book/clauses/exhibits.md#L65) | notice | agent_confirm | — | — | [projection](../formal/coverage.md#L85) |
| [C.tasks](LICENSE#L800-L801) | [exhibits](../formal/book/clauses/exhibits.md#L71) | notice | — | — | 11.1.modified | [projection](../formal/coverage.md#L85) |
| [C.1](LICENSE#L802-L802) | [exhibits](../formal/book/clauses/exhibits.md#L74) | notice | — | — | — | [projection](../formal/coverage.md#L85) |
| [C.2](LICENSE#L803-L803) | [exhibits](../formal/book/clauses/exhibits.md#L77) | notice | — | — | 1.8 | [projection](../formal/coverage.md#L85) |
| [C.3](LICENSE#L804-L806) | [exhibits](../formal/book/clauses/exhibits.md#L80) | notice | — | 11.3(c) | 11.1.source, 11.1.upstream, 11.1.official | [projection](../formal/coverage.md#L85) |
| [C.4](LICENSE#L807-L808) | [exhibits](../formal/book/clauses/exhibits.md#L85) | notice | — | 11.3 | 11.1.event | [projection](../formal/coverage.md#L85) |
| [C.5](LICENSE#L809-L812) | [exhibits](../formal/book/clauses/exhibits.md#L89) | notice | agent_secrets | — | 1.7 | [projection](../formal/coverage.md#L85) |
| [C.scope](LICENSE#L813-L816) | [exhibits](../formal/book/clauses/exhibits.md#L94) | notice | — | — | 1.4, 1.10, 1.7 | [projection](../formal/coverage.md#L85) |
| [C.conflicts](LICENSE#L817-L820) | [exhibits](../formal/book/clauses/exhibits.md#L99) | notice | — | — | — | [projection](../formal/coverage.md#L85) |
