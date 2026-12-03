import pytest

from commercelake.landing import (
    batch_id_for, build_manifest, manifest_key, raw_key, sha256_file,
)

# SHA-256 of the three bytes b"abc" is a well-known published value
ABC_SHA = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


def test_sha256_matches_known_value(tmp_path):
    f = tmp_path / "x.csv"
    f.write_bytes(b"abc")
    assert sha256_file(f) == ABC_SHA


def test_sha256_changes_when_one_byte_changes(tmp_path):
    a = tmp_path / "a.csv"
    b = tmp_path / "b.csv"
    a.write_bytes(b"abc")
    b.write_bytes(b"abd")
    assert sha256_file(a) != sha256_file(b)


def test_batch_id_is_deterministic():
    assert batch_id_for(ABC_SHA) == "sha256-ba7816bf8f01cfea"


def test_raw_key_layout_for_multi_month_file():
    key = raw_key("rees46_electronics_purchase", "multi", ABC_SHA, "kz.csv")
    assert key == (
        "raw/rees46_electronics_purchase/event_month=multi/"
        "batch_id=sha256-ba7816bf8f01cfea/kz.csv"
    )


def test_raw_key_accepts_a_real_month():
    key = raw_key("rees46_multi_category", "2019-10", ABC_SHA, "2019-Oct.csv")
    assert "event_month=2019-10/" in key


def test_unknown_source_system_is_rejected():
    with pytest.raises(ValueError):
        raw_key("rees46_electronic_purchase", "multi", ABC_SHA, "kz.csv")


@pytest.mark.parametrize("bad", ["2020-13", "2020-4", "Oct-2019", ""])
def test_bad_event_month_is_rejected(bad):
    with pytest.raises(ValueError):
        raw_key("rees46_multi_category", bad, ABC_SHA, "x.csv")


def test_manifest_key_uses_the_full_checksum():
    key = manifest_key("rees46_electronics_purchase", ABC_SHA)
    assert key == "raw/_manifests/rees46_electronics_purchase/sha256-" + ABC_SHA + ".json"


def test_manifest_contents(tmp_path):
    from datetime import datetime, timezone

    f = tmp_path / "kz.csv"
    f.write_bytes(b"abc")
    now = datetime(2026, 12, 3, tzinfo=timezone.utc)
    m = build_manifest(f, "rees46_electronics_purchase", "multi", now=now)
    assert m["sha256"] == ABC_SHA
    assert m["size_bytes"] == 3
    assert m["source_file"] == "kz.csv"
    assert m["landed_at"] == "2026-12-03T00:00:00+00:00"
    assert m["s3_key"].endswith("/kz.csv")
    assert "bucket" not in " ".join(m.keys()).lower()