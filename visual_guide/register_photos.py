"""Import the included JPG manifest into the existing image registry."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = ROOT / "assets/images/IMAGE_MANIFEST.json"
registry = ROOT / "visual_guide/image_registry.json"

data = json.loads(manifest.read_text(encoding="utf-8-sig"))
current = json.loads(registry.read_text(encoding="utf-8-sig"))
photos = data["images"]

if len(photos) != 16 or len({p["entity_id"] for p in photos}) != 16:
    raise ValueError("Expected 16 unique priority images")

# Check every photo before modifying the registry.
for p in photos:
    path = ROOT / p["local_path"]
    blob = path.read_bytes()
    if not blob.startswith(b"\xff\xd8\xff"):
        raise ValueError(f"Not a JPEG: {path}")
    if hashlib.sha256(blob).hexdigest() != p["sha256"]:
        raise ValueError(f"Image checksum mismatch: {path}")
    matches = [
        item for item in current["images"]
        if item.get("entity_type") == p["entity_type"]
        and item.get("entity_id") == p["entity_id"]
    ]
    if len(matches) != 1:
        raise ValueError(f"Registry match count != 1: {p['entity_id']}")
    entry = matches[0]
    already_verified = (
        entry.get("verification_status") == "verified"
        and entry.get("sha256") == p["sha256"]
    )
    fields = (
        "local_path", "author", "license", "license_url",
        "source_url", "source_title", "download_url", "sha256",
        "width", "height",
    )
    for field in fields:
        entry[field] = p[field]
    if not already_verified:
        entry.update(
            verification_status="pending",
            verified_by=None,
            verified_at=None,
        )

# Atomic write; existing captions and other slots are preserved.
temp = registry.with_suffix(".json.tmp")
temp.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
temp.replace(registry)
print("PASS: 16 original JPG files matched their checksums")
print("PASS: Image registry updated")
print("Agricultural review remains pending for unverified images")
