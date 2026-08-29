# Hash pinning map

## Resolved dataset pins for this release candidate

- T-MOF-1 canonical 276 hash: `f2b3ba5bb3272101f9d5e1fecbe472061202efef7c43d2f1638ff7928c826077`
- T-MOF-2 canonical 869 hash: `70b4c338eb6795557ee7f86419d0775a11c68b6e566f5200c1111835156698e6`
- T-MOF-3 canonical 117 hash: `8e6fbb89aa2e9240095e857c0cac7f9a3929a85b058a2b6280fd09758f52c415`
- T-MOF-4 canonical 8 hash: `5629d0b0b27357adf54cf4cd82ea338feddf03183e72c8a4498acfd109975ce8`
- Combined 1,270-item authority hash: `365e826f1b237a1148c82c1931456cfed5ae91cd855b99a61ce54cabd53f43cb`
- Anonymous release-record hash: `fa00e65e29f2760a50feaeac4b69341da4796ac5820ca35584b213f9e0981839`
- Closed-book template SHA-256: `388103ddc8f02a6826f5622212ea48df14e3ea0dd0f337fd443e6ed7e0dc2a1b`
- Historical Plain-RAG system template SHA-256: `a88ff632bb6cf65528c1a180217a59d6534857aae991f3bc70d2a9bacb8dc9e5`

The existing evaluation configuration's `dataset.track1_manifest_hash` remains the T-MOF-1/2/3-only
hash `d2cc9de95830e6c98277b76daad0f3eafd1f132df9520177387ac32d17a3affd`, because T-MOF-4 is harness-only.
For a release-level all-task pin, use the 1,270-item authority hash above. Do not overwrite one with
the other without renaming the field to make its scope explicit.

## Track-2 values that are historical, not valid rc3 execution pins

- Historical corpus snapshot: `cadaa9d012dfd01628aba0e3145e6cef52c59ae783c9e2d4373d1efaf73e2044`
- Embedder: `Qwen/Qwen3-Embedding-4B`
- Embedder revision: `5cf2132abc99cad020ac570b19d031efec650f2b`
- Chunking: 512 tokens, 64 overlap; top-k 8; exact cosine
- Historical 1,299-question hash: `075a0272926c255c459211e38c9bb68cf8340fd27768883e995294e94942c192`

The corpus snapshot may be reused only if the corpus itself remains the chosen release corpus.
The question hash, question embeddings, retrieval packs, and per-run manifest hashes must be
regenerated for 276/869/117 because the historical snapshot used 405/869/25.

## Exact eval_config fields to resolve before a future paper rerun

- `tracks.2_rag.template`: point to `prompts/plain_rag_system.txt` and pin `a88ff632bb6cf65528c1a180217a59d6534857aae991f3bc70d2a9bacb8dc9e5`.
- `tracks.2_rag.corpus_snapshot`: use the selected corpus manifest hash, not `PIN_HASH`.
- `tracks.2_rag.retriever.embed_model`: set `Qwen/Qwen3-Embedding-4B` and add the revision above.
- `tracks.3_oracle_paper.template`: recover or author the actual oracle template, commit it, and pin its SHA-256.
- `tracks.3_oracle_paper`: additionally pin `oracle_index.json` and the paper-slice implementation/hash.
- `tracks.4_harness.repo_commit`: pin the integrated commit actually used for the harness run.

Those track execution pins are intentionally not fabricated in this benchmark-body archive.
