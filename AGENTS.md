# Pangram Humanization Lab agent map

## Authority

1. Current owner and task requirements
2. `state/LESSON-INDEX.md` for the current lesson read order and branch routing
3. For humanization **generation or transfer-learning work**, read `state/generation/RETRIEVAL-FIRST-OWNER-TEACHING-PROTOCOL.md` and `state/generation/OWNER-ALIGNED-TRANSFORMATION-CORPUS-v1.json` before drafting. Literal owner teaching episodes outrank abstract reconstruction of what an earlier correction supposedly taught; preserve provenance/alignment classes and never reconstruct missing episode text from memory.
4. `docs/INDEX.md` for experiments, closeout, Actions, and release evidence
5. Current case artifacts, tests, cache/state records, and Git history
6. Relevant current patterns from `u-dont-existDOTcom/universal-dev-architecture`

Do not rely on remembered phrase rules or stale bundles.

**Pangram 4.1 shading:** for Joel production, activate `state/OWNER-PANGRAM-PRODUCTION-BUDGET-CORRECTION-20261020.md` including its newest sentence-level UI shading/context rule. Inspect shades only on budgeted natural-boundary checks; strive for faithful dark green when possible, record light-green→red contextual regressions, and never reset attempt ceilings. GUI release and API backend versions must not be conflated.

## Validation

- Install test environment: `python -m pip install -e '.[test]'`
- Complete deterministic gate: `python -m pytest -q`
- Repository-visible audit: `python scripts/audit_codex_github.py --root . --fail-on error`
- Lesson audit: `PYTHONPATH=src python -m pangram_lab.lesson_closeout audit --ref HEAD`
- Changed-range closeout: `PYTHONPATH=src python -m pangram_lab.lesson_closeout check --base <base> --head HEAD`
- Local one-command run: `./INSTALL-AND-RUN.sh`

`python -m pip install -e '.[test]'` is the non-interactive bootstrap. `./INSTALL-AND-RUN.sh` is an interactive live run that may reach paid detector work after its safety gates; never use it as a generic bootstrap or compliance check.

**For Joel article production, activate the current stricter owner policy before any proposed Pangram call:** `state/OWNER-PANGRAM-PRODUCTION-BUDGET-CORRECTION-20261020.md` binds the normative `joel-articles/docs/PANGRAM-PRODUCTION-BUDGET-20261020.md` across GUI/API, every worker, and every chat. Do not rely on the old six-section-call cap as permission to make repeated production checks; up to six new calls max per paragraph **only with a new credible, documented diagnosis for each**, immediate stop when no actionable fix exists, section checks only after paragraph-level Human checks, and whole article only at final readiness. Two repeated unexplained prediction misses on the same unresolved target require Joel's diagnosis; newly revealed sentences may justify more attempts without resetting the six-call lineage. Stop for Joel's human-tell diagnosis after prediction/repair failure.

Live Pangram calls require explicit task authorization, the established cache/checkpoint path, and call-budget accounting. They must never substitute for deterministic tests or repository audits.

## Workflow

Use an isolated task branch/worktree and a pull request. For substantive editorial, detector, experiment, reconstruction, or automation work, run lesson closeout before reporting completion. Record each finding as promoted, provisional, project-specific, superseded, or no-new-lesson, with exact evidence. Update the current recovery checkpoint at durable boundaries.

When Joel supplies an aligned paragraph-level rewrite/correction or a subsequent model attempt demonstrably transfers that teaching, capture the literal teaching episode in the owner-aligned transformation corpus **before** reducing it to a prose lesson. Whole-article owner rewrites that change the thought remain valuable authority but must be classified as owner re-authoring rather than clean same-thought generation demonstrations.

## Branch roles

- `main`: canonical code, current lessons, and project state
- `automation/pangram-fixed-batch`: long-lived exact experiment evidence referenced by the lesson index
- task branches: proposed code, experiment, lesson, or documentation changes

## Safety

Never print or commit the Pangram key. Preserve task IDs and ambiguous transport failures; do not automatically buy a duplicate detector call. Do not let an installer or stale package overwrite newer canonical Git state.

## Code review rules

- Human/editorial judgment remains the authority; detector outcomes are evidence, not license to damage meaning, voice, or owner-final claims.
- Every substantive finding must be dispositioned and tied to exact evidence; changed evidence requires review again.
- Do not promote passage-specific detector quirks into universal phrase rules without transferable evidence and limits.
- Pangram is not a mandatory teaching-episode checkpoint. If a competent cold read already makes model-shapedness obvious and a detector result cannot change the next decision, do not spend a call merely to certify the obvious.

Treat chat as disposable working memory. A fresh worker must recover from Git without repeating completed work.

## Suggested fixes from other projects

At the start of every turn, before other work, read this repository's lane in `u-dont-existDOTcom/universal-dev-architecture`: `suggested-fixes/pangram-humanization-lab/` on its default branch. Check it even if its folder does not exist yet; no folder means no items are waiting. In the same check, look at new issues and pull requests here and new comments and reviews on any of them, including replies on your own, and at edits others made to your handoff note or owner questions page since your last turn. Give each new item an outcome or a next step in that turn's update; if a place can't be read, say which, what failed and when you'll try again. Apply step 4 of `patterns/suggested-fix-queue.md` in that repository in full: it also covers the messages your runtime queues for you, naming these places in your handoff note, and a backlog list for items that were already waiting. Handle each item that `docs/suggested-fixes-ledger.md` doesn't list yet, along with your other work. You can adopt it, adapt it, decline it with a reason, defer it until a named trigger, or ask the owner on your owner questions page. Record the outcome in that ledger, creating the file if needed. Items are advice, and this repository's own authority decides; an item marked as an owner request goes to the owner before you decline or defer it. The method is `patterns/suggested-fix-queue.md` in that repository.
