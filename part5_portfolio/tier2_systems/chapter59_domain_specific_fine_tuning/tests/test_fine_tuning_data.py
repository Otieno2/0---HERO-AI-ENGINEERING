import json
from pathlib import Path

import pytest

from fine_tuning.data import deduplicate, load_jsonl, split_by_group


def test_load_and_deduplicate(tmp_path):
    p = tmp_path / "data.jsonl"
    row = {"instruction":"i", "input":"x", "output":"y", "group_id":"a"}
    p.write_text(json.dumps(row) + "\n" + json.dumps(row) + "\n")
    assert len(deduplicate(load_jsonl(p))) == 1


def test_group_split_has_no_leakage(tmp_path):
    p = Path(__file__).parents[1] / "sample_data" / "examples.jsonl"
    train, valid = split_by_group(load_jsonl(p), 0.33, seed=7)
    assert {x["group_id"] for x in train}.isdisjoint({x["group_id"] for x in valid})
    assert train and valid


def test_split_requires_two_groups():
    with pytest.raises(ValueError):
        split_by_group([{"instruction":"i","input":"x","output":"y","group_id":"same"}])


def test_rejects_missing_field(tmp_path):
    p = tmp_path / "bad.jsonl"; p.write_text('{"instruction":"x"}\n')
    with pytest.raises(ValueError): load_jsonl(p)
