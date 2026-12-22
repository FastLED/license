# RC4-DRAFT in three seconds

- **Unchanged?** No public post.
- **Monetized changes?** Share them publicly.
- **Shipping copies?** Give source access.

For the FastLED Reciprocal License draft 1.0-rc4-draft. Check the license that came with your copy. Repeat for each version and activity. The full license controls.

## Follow the chain

Choose the first matching row in each step. Keep earlier duties as you go. If a fact is unclear, get review before relying on an exception.

For example, selling a device with the unchanged library skips public posting but still requires giving buyers source access and instructions.

<a id="step-1"></a>

### 1. Did you change the covered code?

| If this fits | Then | Next |
|---|---|---|
| **IF** I used it unchanged or only called its API from separate files | No public posting required for this use, even commercially. Your independent files can stay private. | [Step 8](#step-8) |
| **ELSE IF** I changed a covered file or put covered code in another file | Check that version. Copying, pasting, amalgamating, or embedding covered source text counts; ordinary #include/import, public API macro calls, and header template/inline instantiation during compilation do not. | [Step 2](#step-2) |
| **ELSE** I am unsure where the boundary falls | Review the affected files before relying on the exception. Check delivery separately. | [Step 8](#step-8) |

[§§1, 11.2](LICENSE#L590-L608)

<a id="step-2"></a>

### 2. Who made or controls this version?

| If this fits | Then | Next |
|---|---|---|
| **IF** I made, commissioned or control the changes | Control includes management power or at least 50% (including 50/50 joint ventures) ownership. Check what you receive in return, even if no copy changes hands. | [Step 3](#step-3) |
| **ELSE IF** I only resell someone else's work and did none of those things | Resale alone creates no new public posting duty for you. | [Step 8](#step-8) |
| **ELSE** Ownership, commissioning or control is unclear | Get the facts reviewed before commercial use. | [Step 8](#step-8) |

[§§1.14, 11.1](LICENSE#L152-L583)

<a id="step-3"></a>

### 3. What is the version used for?

| If this fits | Then | Next |
|---|---|---|
| **IF** A sale, lease, paid license or other transfer for value of the version or a product containing it (excluding intra-group transfers within 'You' and exclusive internal/supply-chain contractor engagements) | Even a small payment or entitlement to payment counts. | [Step 4](#step-4) |
| **ELSE IF** It plays a substantial role in a monetized service, internal process or specifically funded deliverable (excluding intra-group transfers, exclusive internal/supply-chain contractor engagements, and bona fide education/research/media coverage under §11.1(ii)) | Check paid, sponsored or ad-supported work. A retired tool can still count. | [Step 4](#step-4) |
| **ELSE IF** Only unpaid private development, evaluation, unrestricted support, or an intra-group / exclusive internal/supply-chain contractor engagement or transfer | No public post yet. An internal or exclusive contractor transfer alone does not trigger one. Recheck later uses. | [Step 8](#step-8) |
| **ELSE IF** Only genuine teaching, research, discussion or media coverage | The exemption can cover tuition or general ads. If you sell usable code, access or a qualifying commercial output, use the commercial branch instead. | [Step 8](#step-8) |
| **ELSE** Something else or the contribution is unclear | Check the definitions before assuming an exemption. A customer being a school is insufficient. | [Step 8](#step-8) |

[§11.1](LICENSE#L522-L583)

<a id="step-4"></a>

### 4. Do you have separate written permission for this act?

| If this fits | Then | Next |
|---|---|---|
| **IF** Every necessary rightsholder or a fully authorized representative granted it | Skip public return for that act only. Check every other act and version separately. | [Step 8](#step-8) |
| **ELSE IF** No, or I only have oral or incomplete permission | Use the ordinary public return rule. Maintaining the license text gives no grant authority. | [Step 5](#step-5) |
| **ELSE** The scope or authority is uncertain | Get review even if you already published. Check the ordinary route in the meantime. | [Step 5](#step-5) |

[§11.3(g)](LICENSE#L702-L709)

<a id="step-5"></a>

### 5. Where can you publish the complete source?

| If this fits | Then | Next |
|---|---|---|
| **IF** A usable official repository or reporting location exists | Use a discoverable public fork of upstream with the exact base (on the default or a clearly identified branch/tag/release, listed in the public fork network or linked at the Official Reporting Location), a public pull request preserving the full source or a reconstructable delta against an exact commit, or an official public patch report with exact base, complete diff and description. A qualifying fork needs no separate alert. Preserve complete Exhibit C (§11.7(a)) with the public source-location mechanism. | [Step 6](#step-6) |
| **ELSE IF** Neither official route is usable | Publish the same complete material at another stable public location. Convenience alone is insufficient. Preserve complete Exhibit C (§11.7(a)) with that public source-location mechanism. | [Step 6](#step-6) |
| **ELSE** I cannot establish a usable route | Resolve the route before proceeding. A private upload or buyer-only download cannot substitute for public access. | [Step 6](#step-6) |

[§§11.1, 11.3(b–c)](LICENSE#L629-L664)

<a id="step-6"></a>

### 6. Was the complete version public in time?

| If this fits | Then | Next |
|---|---|---|
| **IF** Yes, on or before the first (earliest) qualifying event date | Use calendar days in the acting entity's principal place of business (or residence for an individual, or UTC if none). For pre-orders, tied funding, or prepaid subscriptions received before a version exists or enters monetized use, the deadline is no later than first deployment, distribution, or monetized use. A qualifying repository public since development began can count. | [Step 7](#step-7) |
| **ELSE IF** The first (earliest) event is still ahead | Publish by that date (or by first deployment/distribution/monetized use for pre-orders or prepaid subscriptions) in the acting entity's principal place of business (or residence for an individual, or UTC if none). Include build instructions, scripts, configuration and dependency versions. Test reconstruction and public access. | [Step 7](#step-7) |
| **ELSE** No, or the source was incomplete, gated or late | Pause affected acts. Correct the gap and check reinstatement. Later publication does not erase a missed deadline. | [Step 7](#step-7) |

[§11.3(a–c)](LICENSE#L609-L664)

<a id="step-7"></a>

### 7. Does the complete source stay public?

| If this fits | Then | Next |
|---|---|---|
| **IF** Yes, or I am planning publication | Keep it readable without payment or login, cloneable and forkable where supported. Before removing a fork, verify full merger or an independently complete pull request. Keep unmerged changes public. | [Step 8](#step-8) |
| **ELSE IF** An outside party took it down or an accidental/unintentional outage removed it and no qualifying copy survives | Republish the same material at another qualifying location within 30 days of learning or receiving written notice. If late, check breach and reinstatement. | [Step 8](#step-8) |
| **ELSE IF** I deliberately hid, deleted, or rewrote history to erase the only copy | There is no outage grace period. Restore access and review the breach. Reopening the fork cannot erase the gap. | [Step 8](#step-8) |
| **ELSE** Access failed or I cannot verify what happened | Check the history and surviving copies. One failed fetch does not establish intentional withdrawal. | [Step 8](#step-8) |

[§11.3(d–f)](LICENSE#L665-L701)

<a id="step-8"></a>

### 8. Are you giving anyone copies?

| If this fits | Then | Next |
|---|---|---|
| **IF** I do not give anyone a copy | No recipient delivery step for this use. Keep any public posting duties above and preserve complete Exhibit C (§11.7(a)) with any Section 11.3 source-location mechanism. | [Step 10](#step-10) |
| **ELSE IF** I give people source only | Pass on the complete license, identify the terms and tell recipients how to get them. Preserve source rights and notices. | [Step 9](#step-9) |
| **ELSE IF** I ship a binary, device or both source and binary | Give recipients timely, reasonable access to the covered source and instructions to get it. Charge at most delivery cost. Preserve source rights even under different binary terms. A public link alone is insufficient without telling recipients. | [Step 9](#step-9) |
| **ELSE** I am unsure whether a transfer counts | Review delivery separately, including contractor transfers and free copies. | [Step 9](#step-9) |

[§§3.1–3.4, 11.3(h)](LICENSE#L240-L292)

<a id="step-9"></a>

### 9. Which distribution terms apply?

| If this fits | Then | Next |
|---|---|---|
| **IF** You combine under §3.3, or a recipient elects, an eligible secondary license (without Exhibit B) | For both the combining distribution and that recipient's copy, the elected license controls actual conflicts — except combining, election, or re-acquisition never excuses Section 11.3 for Modifications You created, commissioned, or control prior to or outside a downstream Secondary License election. Keep notices as far as permitted. Prior breaches remain. | [Step 10](#step-10) |
| **ELSE IF** Ordinary license distribution, including a larger work | Include the full license and complete Exhibit C with source and source-location mechanisms. Keep existing notices except necessary factual corrections. Independent files can use other terms. | [Step 10](#step-10) |
| **ELSE** I need another exception or extra terms | Keep ordinary delivery and Exhibit C duties unless an exception applies. Get review. Offer support or warranties only on your own behalf. Do not restrict recipients' source rights. | [Step 10](#step-10) |

[§§3, 11.6–11.7](LICENSE#L741-L790)

<a id="step-10"></a>

### 10. Are you adopting this license for a project?

| If this fits | Then | Next |
|---|---|---|
| **IF** I am adopting the draft | Confirm your authority. Specify the version (omission defaults to this version only) and official locations, preserve the generic Exhibit C and use Exhibit A or the permitted identifier. Check Exhibit B before blocking secondary licensing. | [Step 11](#step-11) |
| **ELSE** I am using an existing project | Check the version offered with your copy (omission defaults to this version only). | [Step 11](#step-11) |

[§10.2, §11.7 and Exhibits A–C](LICENSE#L760-L864)

<a id="step-11"></a>

### 11. Is an AI agent preparing changes?

| If this fits | Then | Next |
|---|---|---|
| **IF** An agent is preparing changes | Reading alone adds no agent liability. Exhibit C creates no additional license conditions, damages, or remedies beyond Section 11.7(a). Identify the base, preserve notices, prepare the patch and warn before monetization. Confirm permission before posting. Withhold secrets and unrelated code. Escalate conflicts. | [Step 12](#step-12) |
| **ELSE** No agent is involved | Keep the obligations already identified. | [Step 12](#step-12) |

[Exhibit C](LICENSE#L831-L864)

<a id="step-12"></a>

### 12. Is there a breach, dispute or other obstacle?

| If this fits | Then | Next |
|---|---|---|
| **IF** I missed a condition | Only grants conditioned on that term (§2.7) terminate (breaches solely of §§11.3, 11.7(a), or both affect copyright only, not patents, even if §§3.1–3.4 are implicated). Check each contributor. Becoming compliant restores affected rights provisionally. Check the 60-day notice and 30-day cure rules. First-notice cures (already compliant or within 30 days) cannot be defeated by written final termination. Repeat violations or late cures convert to ongoing 60 days after compliance and written notice of compliance to that Contributor unless explicitly and finally terminated in writing. | End |
| **ELSE IF** A law, court order, patent claim or dispute is involved | Get review. Comply as far as possible and document legally blocked terms as required. A private NDA alone does not qualify. Patent litigation can affect grants. | End |
| **ELSE** No known obstacle | Follow every applicable step above. Recheck when the version, use, recipient or public access changes. | End |

[§§4–5](LICENSE#L309-L362)

## What to include and what to check

Public means stable access without payment, login or approval. Include everything needed to rebuild the covered part, including scripts, configuration and dependency versions. Separate private material and secrets without removing required covered code. If that is impossible, stop and seek review before posting.

Check the actual grant and version. Earlier licenses remain in place. This license does not give blanket patent or trademark rights. Read §§6–10 for warranty exclusions, liability, disputes and version choices.

[Full draft](LICENSE) · [Clause coverage](../COVERAGE.md) · [Interactive checklist (GitHub Pages)](https://fastled.github.io/license/DECISION.html)
