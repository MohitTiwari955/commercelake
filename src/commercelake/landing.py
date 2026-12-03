"""Landing helpers: fingerprint a file, build S3 keys, build a manifest.

Nothing in this module talks to AWS, so it is safe and fast to test.
"""

import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path

SOURCE_SYSTEMS = ("rees46_multi_category", "rees46_electronics_purchase")

# "multi" for a file that spans several months, otherwise a real month like 2020-04
MONTH_PATTERN = re.compile(r"^(multi|\d{4}-(0[1-9]|1[0-2]))$")


def sha256_file(path, block_size=1024 * 1024):
    """SHA-256 of a file, read in 1 MB blocks so the whole file is never in memory."""
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(block_size), b""):
            sha.update(block)
    return sha.hexdigest()


def batch_id_for(checksum):
    """A batch id that is the same every time for the same file contents."""
    return "sha256-" + checksum[:16]


def _check_inputs(source_system, event_month):
    if source_system not in SOURCE_SYSTEMS:
        raise ValueError("Unknown source_system: %r" % source_system)
    if not MONTH_PATTERN.match(event_month):
        raise ValueError("event_month must be 'multi' or YYYY-MM, got %r" % event_month)


def raw_key(source_system, event_month, checksum, filename):
    """Where the file lives in S3 (the key, without the bucket name)."""
    _check_inputs(source_system, event_month)
    return "raw/%s/event_month=%s/batch_id=%s/%s" % (
        source_system, event_month, batch_id_for(checksum), filename,
    )


def manifest_key(source_system, checksum):
    """Where the logbook entry lives. If this key exists, the file was already landed."""
    return "raw/_manifests/%s/sha256-%s.json" % (source_system, checksum)


def build_manifest(path, source_system, event_month, checksum=None, now=None):
    """The logbook entry for one file. Contains no bucket name and no credentials."""
    path = Path(path)
    checksum = checksum or sha256_file(path)
    now = now or datetime.now(timezone.utc)
    return {
        "source_system": source_system,
        "source_file": path.name,
        "size_bytes": path.stat().st_size,
        "sha256": checksum,
        "event_month": event_month,
        "batch_id": batch_id_for(checksum),
        "s3_key": raw_key(source_system, event_month, checksum, path.name),
        "landed_at": now.isoformat(),
    }