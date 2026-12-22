# Provenance

## Mozilla Public License 2.0

`MPL-2.0.txt` is the unmodified plain-text MPL 2.0 published by Mozilla:

- Source: https://www.mozilla.org/media/MPL/2.0/index.f75d2927d3c1.txt
- Retrieved: 2026-08-24
- SHA-256: `452bf527cba6c1635f7c8d4a756c06ae3d2cbb50e020e612ac40cdee0233781f`

`LICENSE` is a **modified version** of this text, created under the
permission in MPL 2.0 Section 10.3. It is renamed, adds the Reciprocal Terms
as Section 11, and adapts Sections 1.4, 1.5, 1.8, 2.3, 2.4, 2.7, 3.1, 3.3,
3.4, 3.5, 4, 5.1, 9, 10.1-10.3, and all three Exhibits. `MPL-2.0.txt` is
retained solely so reviewers can diff the modified instrument against the
unmodified base; it is not part of the license and is not incorporated by
reference. FastLED Reciprocal License 1.0-rc3 permits verbatim copying of its
canonical text but does not grant permission to publish altered text as a
FastLED Reciprocal License.

The canonical repository publishes reusable text. Its maintainers do not gain
ownership or licensing authority over software merely by maintaining this
instrument.

## Release-candidate snapshots

Material revisions receive a new release-candidate identifier. Versioned
research records must cite an immutable commit rather than `main`.

| Version | Immutable source | SHA-256 of `LICENSE` | Git blob |
|---|---|---|---|
| 1.0-rc1 | [`40ee7108f4b46b6b8fb1976f5c8b3cd996bdfb42`](https://github.com/FastLED/license/blob/40ee7108f4b46b6b8fb1976f5c8b3cd996bdfb42/LICENSE) | `796cef1d065c002d315c54396554eb7ec8370508a8e8603eb854d565f439739f` | `01e0e8f0586888866bed9e83419e6135129fa248` |
| 1.0-rc2 | [`e994509b79e1daf6c8ed268f0482cc1709b4043b`](https://github.com/FastLED/license/blob/e994509b79e1daf6c8ed268f0482cc1709b4043b/LICENSE) | `a42aa7bb2925ba62054e14d6f4b32b2d1358270f0ac61cd7ec753a1ac00db7eb` | `9c4623d9a3dec259f265f9f52d0fd00fca04cb88` |
| 1.0-rc3 | [`8a92a8739f337c5a47e2ca8409b602d41c8c3d6e`](https://github.com/FastLED/license/blob/8a92a8739f337c5a47e2ca8409b602d41c8c3d6e/LICENSE) | `c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67` | `785e0c70502ab45127cdb892332c910099b1678a` |

## Formal-methods language bakeoff archive

In [Issue #33](https://github.com/FastLED/license/issues/33), ten formal
verification languages (Lean 4, Isabelle/HOL, LegalLean, Z3/SMT, L4, Clingo/ASP,
Alloy, Catala, Charter, and TLA+) were benchmarked across 765 scored checks.
**Lean 4** tied for first (100/100) and won the tie-break on standalone replay
speed, zero-mathlib footprint, and proof ergonomics, paired with Z3 for
independent SMT probes.

To keep `main` focused on the maintained Lean 4 specification, the 177-file
historical `verification/` bakeoff tree was archived under an immutable
annotated git tag and removed from `main` in
[#85](https://github.com/FastLED/license/issues/85):

- Archive tag: [`archive/language-bakeoff-2026`](https://github.com/FastLED/license/tree/archive/language-bakeoff-2026/verification)
- Immutable commit: [`0acc96c6f9225e4f560e5304898c5b751fc371eb`](https://github.com/FastLED/license/tree/0acc96c6f9225e4f560e5304898c5b751fc371eb/verification)

## Ripgrep

`tools/license_headers.py` pins ripgrep 14.1.1 release assets and the
SHA-256 values published alongside those assets by BurntSushi/ripgrep. No
ripgrep binary is committed to this repository.
