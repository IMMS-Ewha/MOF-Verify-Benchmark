#!/usr/bin/env python3
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED = {"T-MOF-1": 276, "T-MOF-2": 869, "T-MOF-3": 117, "T-MOF-4": 8}
EXPECTED_RELEASE_HASH = "fa00e65e29f2760a50feaeac4b69341da4796ac5820ca35584b213f9e0981839"
EXPECTED_R2_COUNT = 11
EXPECTED_R2_SOURCE_HASH = "0e744024fb4a9e3bbfbff01a68159386dd06656a73809b9600f8428c4c0f60fb"
EXPECTED_R2_RELEASE_HASH = "a1e41dbcf8bff3c739d6861411a2166cb18eff64715ba6739592ce46bcb34260"

def canonical_hash(items):
    payload = json.dumps(sorted(items, key=lambda x: x["item_id"]), sort_keys=True,
                         separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()

items = [json.loads(line) for line in (ROOT / "data/items.jsonl").read_text(encoding="utf-8").splitlines() if line]
counts = Counter(item["task"] for item in items)
assert dict(counts) == EXPECTED, (counts, EXPECTED)
assert len(items) == 1270
assert len({item["item_id"] for item in items}) == 1270
assert items == sorted(items, key=lambda x: (int(x["task"].rsplit("-", 1)[1]), x["item_id"]))
assert canonical_hash(items) == EXPECTED_RELEASE_HASH
r2 = [json.loads(line) for line in
      (ROOT / "candidates/t-mof-3-expert-seed-round-2/items.jsonl").read_text(encoding="utf-8").splitlines()
      if line]
assert len(r2) == EXPECTED_R2_COUNT
assert len({item["item_id"] for item in r2}) == EXPECTED_R2_COUNT
assert all(item["task"] == "T-MOF-3" for item in r2)
assert not ({item["item_id"] for item in items} & {item["item_id"] for item in r2})
assert r2 == sorted(r2, key=lambda x: x["item_id"])
assert canonical_hash(r2) == EXPECTED_R2_RELEASE_HASH
assert all("rationale" not in item["gold"] and "provenance" not in item for item in r2)
r2_questions = [json.loads(line) for line in
                (ROOT / "candidates/t-mof-3-expert-seed-round-2/questions.jsonl").read_text(encoding="utf-8").splitlines()
                if line]
r2_answers = [json.loads(line) for line in
              (ROOT / "candidates/t-mof-3-expert-seed-round-2/answer_key.jsonl").read_text(encoding="utf-8").splitlines()
              if line]
assert [item["item_id"] for item in r2_questions] == [item["item_id"] for item in r2]
assert [item["item_id"] for item in r2_answers] == [item["item_id"] for item in r2]
for item in items:
    assert item["gold"]["evidence"]
    assert "rationale" not in item["gold"]
    assert "provenance" not in item
    for evidence in item["gold"]["evidence"]:
        assert not (evidence["kind"] == "cif" and evidence.get("source") == "csd")
assert not list(ROOT.rglob("*.pdf"))
assert not list(ROOT.rglob("*.cif"))
print("VALID", len(items), dict(counts), "candidates", len(r2),
      "archive_records", len(items) + len(r2), EXPECTED_RELEASE_HASH,
      EXPECTED_R2_SOURCE_HASH, EXPECTED_R2_RELEASE_HASH)
