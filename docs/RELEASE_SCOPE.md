# Release scope

## Included now

- T-MOF-1: exactly 276 current claim-verification items.
- T-MOF-2: all 869 canonical synthesis-condition items, regardless of historical per-track coverage.
- T-MOF-3: exactly 117 wired evidence-sufficiency items (round 1 + 7 expert-authored + round 3).
- T-MOF-4: exactly 8 computational-verification items from the frozen MLIP convergence set.
- T-MOF-3 expert-seed round 2: all 11 numerical-comparison candidates, stored separately under
  `candidates/` pending the meeting's membership decision.
- Questions, gold verdicts, evidence, splits, and control labels are preserved; contributor/process
  rationale and internal provenance fields are intentionally omitted for anonymous review.

## Not counted as canonical membership

- T-MOF-1's removed 129 perturbed-hypothesis items and the superseded 405-item Track-2 population.
- T-MOF-3 expert-seed round 2: included in the ZIP, but not merged into `data/items.jsonl` or the
  1,270-item authority hash until the team decides whether T-MOF-3 becomes 128 items.
- Model answers, result tables, cost/latency receipts, retrieval packs, embeddings, and source bytes.

## Track applicability

Every included T-MOF-1/2/3 item is intended for all four conditions: track_1_closed_book, track_2_plain_rag, track_3_oracle, track_4_harness.
T-MOF-4 is intended only for `track_4_harness`. Historical execution coverage must not be encoded
as benchmark membership.

The combined canonical authority hash is `365e826f1b237a1148c82c1931456cfed5ae91cd855b99a61ce54cabd53f43cb`. Repository URL, branch,
commit, contributor identity, and institutional affiliation are intentionally absent.
