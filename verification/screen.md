# Level 0 • Linux x86-64, 19 December 2026

The shortlist required repeatable headless execution, structured answers and
a working adapter without moving legal reasoning into the adapter. Screening
is specific to these artifacts and resources. A blocked package is not evidence
against the underlying logic. We overlapped downloads and isolated each author's
work. The first eight entries specified in issue 33 were started in parallel.
The blind authors had the protocol, reference texts and variant copies but no
other model or expected results. The visible issue and protocol do disclose the
intended semantics and some examples. This tests implementation and review,
not independent discovery of the entire legal specification.

## Rebuild the ten working entries

Use a clean export of the benchmark with Python 3.11+ (trial used 3.15.1).
The harness uses only the standard library. Use a separate environment for
test dependencies with `uv sync --frozen`. No installation runs in a model.
Install just the tools needed for the requested rows. Linux Nix trial used
`nix-build '<nixpkgs>' -A NAME -o /absolute/scratch/NAME` per package with
the [plan](plan.md) snapshot. The exact signed cache outputs are listed in
[nix-paths.txt](nix-paths.txt). With Nix and cache access, restore those via
`xargs nix copy --from https://cache.nixos.org < verification/nix-paths.txt`.
Put each resulting bin directory on PATH. Other installations of the same
versions can also supply these commands.

|Entry|Version, provenance and setup|Diagnostics and limits|
|---|---|---|
|lean|lean4 4.29.1 Apache-2.0|Bundled JSON support. No Mathlib or Lake packages. Kernel errors identify the failing lemma.|
|legal|[LegalLean](https://github.com/edu-ap/legal-lean/tree/629d404fbfb352c27af2e1e106d7f309e7a87b7c) MIT on the same Lean|Full Lake build stopped after 300 s fetching Mathlib. Core and Defeasible import no Mathlib. Compile just those modules below. This measures that subset only.|
|isa|isabelle 2025-2 BSD-3-Clause + [LogiKEy CJ_DDL](https://github.com/cbenzmueller/LogiKEy/blob/30cdc2ea6f1411d4f1affdeb105c71280635683c/2020-DataInBrief-Data/CJ_DDL.thy)|Set CJ_DDL to the absolute path of that external file (SHA256 e167f6867d3da9bd8020a2eab5737d9e0c3b81771bc58fd572da1cb73696de42). Keep outside the repo. HOL checks Policy and Bridge with diagnostics on every run.|
|smt|z3 4.16.0 MIT|SMT-LIB simplify for concrete values. Symbolic checks in checks.smt2.|
|asp|clingo 5.8.0 MIT|Use CLI, no Python bindings. Reject missing or multiple verdicts.|
|tla|tlaplus 1.7.4 MIT, TLC 2.19|TLC checks finite states and prints indexed rows.|
|alloy|alloy 5.1.0 MIT and jdk21 21.0.12+8 GPL-2.0 with runtime exceptions as applicable|Set ALLOY_JAR to the absolute share/alloy/alloy5.jar path. Java source launcher, SAT checks and concrete simulation are separate.|
|l4|[Linux x64 VSIX build 117](https://github.com/legalese/l4-ide/releases/tag/l4-ide-build-117) Apache-2.0, CLI 1.7.117|Check SHA256 ba1f5b32073c9ac672e2ad7a1a3e0f1f69ab96bd1f49d0ec19232634844ed609. Unzip extension/bin/linux-x64, make l4 and bundled Z3 executable. Add to PATH. Nix required GMP, zlib and C++ runtime libraries via LD_LIBRARY_PATH. Explicit Z3 trial uses 4.16.0 first on PATH. Record which Z3 resolves for proof reruns.|
|catala|[1.3.2](https://github.com/CatalaLang/catala/tree/80db71ed5a8efead51874ef0a2cc29f84f821158) Apache-2.0|With OCaml 5.4.1, GMP, libffi and pkg-config, create an isolated opam switch with ocaml-system and run `opam install catala.1.3.2`. Activate switch. Two setup retries for conflicting init flags and Nix system dependency detection. Source compiler and interpreter succeeded. Proof command absent and catala-proof missing from this opam index.|
|charter|[69c55ff3](https://github.com/thecharter/charter/tree/69c55ff36a9dcde4ac5105b414447b012b5bda1e) MIT|Build `lake build charter` with Lean 4.24.0 in an isolated source directory. Add .lake/build/bin to PATH. Keep plain Lean on 4.29.1. Tested all 206 build jobs. Coupled integer thresholds remained inconclusive.|

For LegalLean, in a disposable copy of that pinned project, run

```sh
export LEAN_PATH="$PWD"
lean -o LegalLean/Core.olean LegalLean/Core.lean
lean -o LegalLean/Defeasible.olean LegalLean/Defeasible.lean
```

Keep LEAN_PATH exported when returning to this repository. All ten independent
replays use already installed packages. No physical network isolation, hard
memory limit or complete dependency rebuild was verified. Setup budgets were
working targets. RSS is recorded per run, not an aggregate cap. No agent
token billing was exposed. Missing token counts are unknown, never zero.

## Six screened alternatives

|Entry|Trial evidence and disposition|
|---|---|
|[Symboleo compliance checker](https://github.com/Smart-Contract-Modelling-uOttawa/Symboleo-Compliance-Checker/tree/ad00fce2fec247a5910c69a5b81e5d44eedcfbea) MIT|Release 0.1 Symboleo.jar on JDK 21 ran `java -jar Symboleo.jar axioms.txt domdependentAxioms.txt traces.json` in sample/sales_of_goods. First 10 s probe too short, 120 s run produced a compliant situation trace. This checker consumes translated axioms and reports trace compliance. No direct Symboleo-to-verdict interface for the full pilot demonstrated. Retain as trace specialist.|
|[Stipula](https://github.com/stipula-language/stipula/tree/e42f6864d2a12b6784e0b207616aa58e6dbc5535) license unconfirmed|Run Stipula Executable/Stipula-LAN.jar on the supplied License.stipula with closed stdin. After type checking, Agreement.askValues requested input and threw NoSuchElementException. ANTLR 4.13.2 vs 4.11.1 warning. No reproducible batch verdict.|
|[eFLINT](https://gitlab.com/eflint/haskell-implementation) distribution rights require review|Nix haskellPackages.eflint 3.1.0.2 refused evaluation as broken. No working pinned interpreter from this setup.|
|[InstAL](https://github.com/instsuite/instal-stable/tree/ffb6df61dae1737e20e94858ad790b610d2ded82) license unconfirmed|Requires a local Clingo 5.1.0 extension. Reproduced missing instal.clingo. In scratch with Python 3.12 and Clingo 5.8 re-exported as that module, help passed after adding ply, networkx, simplejson, parsec and inflect. examples/nauticalbridge/arriveandbuy failed in InstalMultiShotModel with int missing _rep. No claim about legacy Python.|
|[CL/CLAN](https://www.um.edu.mt/library/oar/bitstream/123456789/22738/1/CLAN_A_Tool_for_Contract_Analysis_and_Conflict_Dis.pdf) license unconfirmed|Footnote 4 download host www.cs.um.edu.mt did not resolve via HTTP or HTTPS. No reproducible release obtained.|
|[Blawx](https://github.com/Lexpedite/blawx/tree/6a717b1920e21236536dcd4877e832cdb100f691) MIT|Documentation and Dockerfile screen only. Experimental browser environment built with swipl:latest and unpinned Django. No pinned standalone headless trial established. Reconsider with a supplied batch adapter.|

## Interchange track

* [ODRL 2.2](https://www.w3.org/TR/odrl-model/) represents action, permission,
  duty and prohibition. It can carry P1–P3 with a project vocabulary. Unknown
  materiality and the T2 clock still require agreed evaluation semantics.
* [LegalRuleML 1.0](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.pdf)
  can exchange rule identities, priorities and defeasibility for E1. No round-trip
  fidelity or independent proof claimed for either standard.
* [DALICC f6716502](https://github.com/dalicc/dalicc/tree/f67165025aa3a8a58bc69bcb5e1da384b6350045/reasoner)
  AGPL-3.0, uses ODRL plus ASP. In an isolated Python 3.12 environment install
  pytest and reasoner/requirements.txt then hexlite==1.4.1 without dependencies
  as documented upstream. In reasoner run
  `uv run --no-project python -m pytest -rs tests/test_conflicts.py tests/test_integration_solver.py`
  with that interpreter active. 18 passed and one missing API contract snapshot
  skipped. Useful for vocabulary-level compatibility. Shares Clingo with ASP,
  so it does not supply a separate proof kernel.
