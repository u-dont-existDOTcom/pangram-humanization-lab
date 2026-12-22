# Parallel genre research workflow — 22 December 2026

**Status:** Proposed on isolated integration branch; first source-selection/design wave launched in fresh delegated contexts. Main project remains OPEN, and no detector spend or training is authorized by this workflow itself.

Owner goal: help the main Pangram genre-generalization work by running multiple chats in parallel. Parent recovery checkpoint: [dry genre transfer](DRY-GENRE-TRANSFER-20261222.md); programme: [genre generalization](GENRE-GENERALIZATION-PROGRAM-20261222.md). Frozen integration base: `b157f0a8e06b3e62badf24919566021551ea9c2d`. Current supervisor/integrator is the coordinating chat; the main project can assume that role on handoff. This is writing-quality and transparent evaluation research. Detector classification is not authorship provenance, and model-generated work must not be represented as human-authored.

## Running the lanes

```mermaid
flowchart TD
  M[Main chat / integrator] --> S[Independent source selection]
  M --> E[Existing evidence + cache inventory]
  S --> F[Frozen development fact packet]
  F --> W1[Fresh baseline writer]
  F --> W2[Fresh genre-native writer]
  W1 --> R[Fresh blinded reader + fidelity check]
  W2 --> R
  R --> M
  E --> M
  M --> D[Single cache-first measurement gate]
  D --> M
  H[Separate holdout custodian] -->|Only after method freeze| F2[Fresh holdout packets]
  F2 --> V[Locked evaluation wave]
```

Use three simultaneous workers plus the coordinator at first; scale only if review/measurement throughput and allowance support it. Chat agents may finish a bounded task and be reused for unrelated nonblind work; use fresh context for every condition whose validity depends on not seeing earlier variants/results. A side chat inheriting main history is NOT independent. Separate chats/workers can share non-sensitive source packets but not prior outcomes or other candidates unless the task explicitly calls for reconciliation.

| Lane | First assignment | Allowed inputs | Return |
|---|---|---|---|
| S1: notice controls | Select 2–3 pre-2022 complete public-domain operational notices, matched length and reader job, without detector labels | Selection rubric, source constraints; public archives | Dated publisher, URL/page/boundary, rights status, length, selection rationale; no detector |
| S2: local-news source pair | Find dated mundane pre-2022 local reporting and matching primary record; build thin fact packet | Public source search, criteria only | Record/report mapping, protected facts and limits, reference boundary; no finished target prose in writer packet |
| E: evidence/cache | Recover existing genuine controls/results, exact hashes/boundaries/model/version, identify comparability and reuse | Known checkpoint and historical evidence (explicitly nonblind) | Inventory, no-repeat candidates, evidence gap |
| W1/W2: writing architecture | Same development packet, one output per assigned independently fresh writer | Frozen facts, genre/audience/purpose and allowed change; development teaching examples unrelated to target | Exact first candidate; assumptions; no scores, prior target or peer output |
| R: independent editorial review | Read candidate as audience, freeze issues; then compare fact map bidirectionally | First read candidate and purpose only; second read source map, no treatment or result labels | Concrete source/meaning/clarity defects with spans, positive rationale, unresolved issues, recommendation |
| H: sealed holdout | Choose fresh source families only after method freeze; do not reveal targets/labels until wave closure | Predeclared strata, sampling plan, source constraints; separate storage | Frozen family manifest, source-only packets, custody/contamination log |

W1 = current ordinary source-faithful editorial method with retrieved exact owner teaching episodes selected by rhetorical function, not another phrase-rule list. W2 = actual genre-native task composition from source/event/function, i.e., identify reader's immediate task, group the facts by related action/time/access/method, then write a complete natural artifact using the genre's existing conventions. No invented details, no mandatory curious-reader sentence test while composing, no forced hooks or padding. Both must use the same facts and comparable model/effort when feasible; compare fresh contexts and preserve treatment differences. If genuine scripts/sources show conventional repetition, plain passive constructions or brevity are appropriate, do not penalize them automatically. Both receive identical editorial and preservation review. For a pure architecture comparison match demonstrations across arms; if differing examples are necessary declare a package comparison, not isolated causality.

## Dispatch and integration contract

- One supervisor owns the shared queue and decisions, not competing writers. Read-only worker packets need no repository write lease. If a worker writes durable artifacts, give it its own branch based on the integration commit with an exclusive writer lease and restrict it to its own paths. It must never update main or this integration branch. Read back exact result bytes before marking integrated. No simultaneous writers on a mutable branch, no force push. Store source rights-sensitive material outside public Git as appropriate.
- Freeze each assigned case ID, family ID, source URL/date, exact fact map, source boundary, operation, audience, allowed deltas, required qualifications, natural output boundary, task version and development/holdout partition before writers see it. Hash source/candidate bytes at integration; retain first draft. Log model/context, disclosed inputs, withheld inputs, method assignment, review findings and dispositions.
- Before any external detector call use established exact-boundary cache and pending-task recovery; freeze prediction and its decision relevance, output bytes/hash, version, preflight review and authorization/budget. Only supervisor operates detector or delegates one leased reservation. Never retry ambiguous paid work, never let independent workers submit, never scan known defective drafts or select among variants by labels. The current production budget across chats remains in force; this wave is developmental, not production certification. No expenditure just because a lane has capacity.
- State sequence: QUEUED -> CLAIMED -> FROZEN_SOURCE -> DRAFTED -> REVIEWED -> READY or WITHHELD -> CACHE/MEASUREMENT (if separately authorized and decision-relevant) -> RECORDED -> RECONCILED. Keep blocked/withheld/failures in denominators, and route retryable work once; preserve a reason for terminal stops. Record authenticity and reader/fidelity separately from detector output. An exact control read is not automatically a candidate; archival human controls are not rewritten to match the detector.
- Compare paired source-family outcomes and first eligible complete deliveries; report sample size, all assigned, withheld/rejected, actual quality/fidelity, predictions and classifier outcome independently. Record edit count/time/cost and first-pass versus eventual success. A family touched by development cannot become a sealed holdout. A holdout leak invalidates that family's holdout inference, not necessarily its writing usefulness.
- Reuse existing evidence where compatible rather than purchase repeated checks. Two distinct failed methods without concrete fresh evidence stop local repair; retain both versions. If source-native analogs or controls materially change the explanation, test a bounded new method only after preflight. Otherwise request one narrow owner diagnosis with exact facts/versions and evidence; do not reopen the same repair loop.
- Keep findings provisional until cross-family evidence, no new global style bans, no training until programme quality/generalization gate. Reconcile useful findings with existing owner corpus, provenance classification, and canonical lesson closeout; do not overwrite any owner-final prose.

## First wave and recovery

`S1`, `S2` and workflow-design review were dispatched in three fresh delegated contexts, with zero detector calls and no write permissions assigned. Their results are not automatically validated by delegation. The design review is not independent evidence about any candidate text. The next steps are integrate the candidate source lists and evidence review, freeze paired writing tasks and allocate fresh baseline/genre-native writers, then a fresh reviewer. The existing notice B is a known development regression; use matched human controls to assess genre/length sensitivity, not another unmotivated rewrite. For A, prefer a new real primary record/report pairing. C2 is a development example, not a held-out or human-authored result.

A coordinating chat reopens this file and the queue/receipt before launching work. The owner should only need to intervene at the existing concrete owner-question, permission or spending gates. No scheduled unattended loop is implied.

## How to run the next wave

The live queue and returned source/evidence receipts are [PARALLEL-GENRE-QUEUE-20261222.json](PARALLEL-GENRE-QUEUE-20261222.json). It is coordinator-only; do not send it or this checkpoint to a blind writer or reviewer. Source lane E found six comparable-length already measured genuine academic paragraphs, but no confirmed previously measured matching operational notice or newspaper excerpt. Reuse exact compatible records, not broad genre-equivalence assumptions.

**Preferred:** the coordinator starts up to three fresh no-history agents with one self-contained packet each; wait for results and reconcile before assigning the next dependency. This route has been exercised here. Persistent sidebar chat creation was attempted and returned an app-tool error; no separate sidebar threads were confirmed.

**Optional local Codex CLI fallback:** from a checkout of this branch, place each frozen individual packet in a separate UTF-8 Markdown file outside the repository's shared packets/history, with distinct names. The source-only packet can be reused across arms, but the method instructions must differ and the writer must not receive the coordinator's queue. Run the dry plan:
```bash
python3 scripts/parallel_genre_dispatch.py /path/to/arm_a.md /path/to/arm_b.md \
  --out /path/to/new-wave
```
When a coordinator explicitly approves live use of the normal model allowance, run the same command with `--run`. By default at most three fresh `codex exec` sessions run concurrently; set `--max-parallel 2` if desired. The launcher refuses a repeated output root, hashes each packet/prompt, writes separate per-lane JSONL/last-message/receipt files and session IDs when returned, has a 900-second per-worker deadline and does not automatically retry. It requests a read-only shell sandbox and tells workers not to call paid services or write to Git. Only the coordinator may publish verified outputs. These are normal CLI sessions, not proof of separate visible chats. Live model execution was not verified; local help, syntax, dry-run/reuse rejection, two mock workers, nonzero exit and timeout containment were verified. No background automation/scheduled job was installed.

**Independence limitation:** a fresh CLI context is not a security-grade information firewall. Shared filesystem/global configuration/connectors may remain accessible; do not claim strict blindness unless the actual context and permitted inputs are verified. For strongest holdout runs choose a genuinely separate fresh context with only the assigned sealed packet, no prior results/reference or other arms' information. Keep local logs private and do not publish them unreviewed.

**Resume:** verify S1/S2/E outputs against their cited exact sources/cache. Freeze the local-news fact packet and run W1/W2 concurrently, then R in a different fresh context. Classification checks, if justified and separately authorized, are serialized through the main worker. No paid calls occurred in this workflow setup and no finding is promoted as a validated writing rule.

Lesson disposition: provisional design and source leads, not validated new writing/measurement evidence. The local launcher is an optional dispatch implementation, not a new scientific method or gate.

## Reconciliation with main (newest checkpoint)

While these independent lanes were working, main advanced to `ae77e48d3ba9a741963d5215c842787c07880e1c`: [Authentic controls and dry genre transfer](https://github.com/u-dont-existDOTcom/pangram-humanization-lab/blob/ae77e48d3ba9a741963d5215c842787c07880e1c/state/generation/authentic-genre-controls-20261222/RESULTS.md). That is the newer evidence frontier. Three genuine controls and independent source-only notices have been measured by main; Montgomery local news is a new successful family after a local repair. A1/A2 and B1/B2/B3 remained AI; main already has the one narrow B3 owner teaching question. This workflow adds no measurements. Do not rerun controls from S1 just because their selection finished, or start a fourth B rewrite. Reserve the three notice sources for an explicit later question. State College 2018 is a distinct new local news family, not Montgomery.

**Next dispatch:** check main immediately before leasing any task. Use three source-selection chats on non-overlapping next-wave strata: (1) technical release note/troubleshooting, (2) practical manual/eligibility FAQ, (3) civil-service correspondence or archival research. Only give category/quality/provenance criteria, not previous detector results. While they work, main handles the open owner question and reviews the returned State College fixture; when ready, run matched fresh writers and blind reader as above. A parallel agent must never turn a reserve source into an extra paid call. The newest main checkpoint controls the frontier even when this branch has not yet merged.

The draft PR is the integration vehicle, not an accepted canonical workflow or a claim of full repository assurance. This setup is complete as a runnable proposal plus a real delegated pilot; further experiment runs, live CLI smoke test, formal holdout and training remain separate unfinished work.
