# MOF-Ground-QA T-MOF-1/2/3/4 v1 release candidate

This archive is an anonymously staged public-benchmark candidate. It contains T-MOF-1/2/3/4
benchmark records in an anonymous release schema. It contains no contributor identity, source PDF,
supporting-information file, CSD CIF, retrieved full-text chunk, model output, repository locator,
internal path, or credential.

## Canonical population

- T-MOF-1: 276 items
- T-MOF-2: 869 items
- T-MOF-3: 117 items
- T-MOF-4: 8 items
- Total: 1,270 items
- Combined canonical manifest hash: `365e826f1b237a1148c82c1931456cfed5ae91cd855b99a61ce54cabd53f43cb`
- Anonymous release-record hash: `fa00e65e29f2760a50feaeac4b69341da4796ac5820ca35584b213f9e0981839`

T-MOF-2 uses one 869-item canonical pool. All 869 items are applicable to Tracks 1-4. A track's
missing source coverage, deferred answer, or abstention is an evaluation result, not dataset
exclusion. No track-specific T-MOF-2 subset is created in this release.

T-MOF-4 contains eight MLIP computational-verification items and applies only to Track 4 harness.
T-MOF-3 expert-seed round 2 is a separate 11-item numerical-comparison candidate set that is not
wired into the frozen 117-item T-MOF-3 evaluation set. All 11 candidates are nevertheless included
under `candidates/t-mof-3-expert-seed-round-2/` so the meeting can decide whether to promote them.
The archive therefore carries 1,270 canonical items plus 11 candidates, or 1,281 records in total.
See `docs/TMOF3_R2_STATUS.md`.

## Files

- `data/items.jsonl`: anonymous release records, sorted T-MOF-1 -> 2 -> 3 -> 4 and then by item_id.
- `data/questions.jsonl`: question-only view.
- `data/answer_key.jsonl`: gold-answer view, including the original 5-way label and normalized 3-way label.
- `data/by_task/`: exact per-task views derived from `data/items.jsonl`.
- `candidates/t-mof-3-expert-seed-round-2/`: all 11 currently unwired T-MOF-3 candidate records,
  with question and answer-key views; these are packaged but are not counted in the canonical hash.
- `manifests/release_manifest.json`: counts, authority hashes, release hash, applicability, and exclusions.
- `manifests/source_references.csv`: DOI/refcode/calculation evidence index.
- `audits/tmof1_prompt_alignment.csv`: 276-ID comparison against the historical 405-item Track-2 question set.
- `prompts/`: the pinned closed-book and historical Plain-RAG system templates.
- `validate_release.py`: dependency-free integrity validator.
- `checksums.sha256`: SHA-256 for every other packaged file.

## Important release status

This is `rc3`, not an externally cleared release. Contributor-attribution prose, repository metadata,
and internal run metadata were removed from the release records; scientific questions, verdicts,
evidence, splits, and control labels were retained. External publication still requires the
release/licence and blind-gold decisions listed in `LICENSE_STATUS.md`.
