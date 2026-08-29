# T-MOF-1 276-item prompt alignment

The current 276-item set is the release authority. Against the historical 405-item Plain-RAG
question snapshot, all 276 item IDs are present, but only 132
question strings are byte-identical and 144 changed.

This was not cosmetic punctuation. The changed items were mainly rewritten from open-ended
structure retrieval, for example `Which CSD structure record is ...?`, into categorical claim
verification, for example `A resolver proposes CSD refcode ... Should this claim be accepted?`.
That changes the task output from a refcode-generation answer to a Yes/No/Uncertain verdict.

Breakdown observed across the two source subsets that form the 276-item authority:

- 141-item subset: 10 changed (6 human-review and 4 reward-conflict rows).
- 135-item subset: 134 changed (124 intake positives plus core/human-review/reward-conflict rows).
- The 132 unchanged rows are chiefly decoy and already claim-shaped questions.

Therefore historical Track-2 outputs for changed prompts are not valid outputs for the released
276-item benchmark. Filtering by item ID is suitable for inventory alignment only; fair Track
comparison requires rerunning those 144 questions. Full old/new text is in
`audits/tmof1_prompt_alignment.csv`.
