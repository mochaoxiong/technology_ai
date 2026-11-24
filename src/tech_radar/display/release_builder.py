"""Immutable release packager, single manifest pointer switcher, and rollback."""

from __future__ import annotations

import hashlib
import os
import shutil
from datetime import datetime
from pathlib import Path

from tech_radar.models import ManifestEntry, RadarBundle, ReleaseManifest


class ReleaseExistsError(FileExistsError):
    """Raised when attempting to overwrite an immutable run_id release directory."""


class RollbackError(RuntimeError):
    """Raised when rollback target run_id is missing or fails SHA-256 verification."""


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp")
    tmp_path.write_text(content, encoding="utf-8")
    os.replace(tmp_path, path)


def stage_release(site_dir: Path, bundle: RadarBundle, report_md: str) -> ManifestEntry:
    """Write immutable release artifacts under site/releases/<run_id>/ and verify."""
    release_dir = site_dir / "releases" / bundle.run_id
    if release_dir.exists():
        raise ReleaseExistsError(f"Release directory already exists: {release_dir}")

    staging_dir = site_dir / "releases" / f".staging_{bundle.run_id}"
    if staging_dir.exists():
        shutil.rmtree(staging_dir)
    staging_dir.mkdir(parents=True, exist_ok=True)

    try:
        bundle_json = bundle.model_dump_json(indent=2)
        bundle_bytes = bundle_json.encode("utf-8")
        bundle_sha256 = hashlib.sha256(bundle_bytes).hexdigest()

        bundle_file = staging_dir / "bundle.json"
        report_file = staging_dir / "report.md"
        bundle_file.write_bytes(bundle_bytes)
        report_file.write_text(report_md, encoding="utf-8")

        # Validate staged bundle round-trip
        RadarBundle.model_validate_json(bundle_file.read_text(encoding="utf-8"))

        staging_dir.rename(release_dir)
    except Exception:
        if staging_dir.exists():
            shutil.rmtree(staging_dir, ignore_errors=True)
        raise

    return ManifestEntry(
        run_id=bundle.run_id,
        report_date=bundle.report_date,
        as_of_utc=bundle.as_of_utc,
        publish_status=bundle.publish_status,
        bundle_path=f"releases/{bundle.run_id}/bundle.json",
        report_path=f"releases/{bundle.run_id}/report.md",
        bundle_sha256=bundle_sha256,
        entity_count=len(bundle.entities),
    )


def load_manifest(site_dir: Path) -> ReleaseManifest | None:
    manifest_path = site_dir / "data" / "manifest.json"
    if not manifest_path.exists():
        return None
    return ReleaseManifest.model_validate_json(manifest_path.read_text(encoding="utf-8"))


def switch_manifest_pointer(
    site_dir: Path,
    new_entry: ManifestEntry,
    *,
    now_utc: datetime,
    retention: int = 30,
) -> ReleaseManifest:
    """Atomically switch site/data/manifest.json (single public commit point)."""
    existing = load_manifest(site_dir)
    entries = [new_entry]
    if existing is not None:
        for old in existing.releases:
            if old.run_id != new_entry.run_id:
                entries.append(old)
    entries = entries[:retention]

    manifest = ReleaseManifest(
        schema_version=1,
        current_run_id=new_entry.run_id,
        updated_at_utc=now_utc,
        releases=entries,
    )
    atomic_write_text(site_dir / "data" / "manifest.json", manifest.model_dump_json(indent=2))
    return manifest


def prune_unreferenced_releases(site_dir: Path, manifest: ReleaseManifest) -> int:
    releases_root = site_dir / "releases"
    if not releases_root.exists():
        return 0
    keep_ids = {r.run_id for r in manifest.releases}
    keep_ids.add(manifest.current_run_id)
    removed = 0
    for child in releases_root.iterdir():
        if child.is_dir() and not child.name.startswith(".") and child.name not in keep_ids:
            shutil.rmtree(child, ignore_errors=True)
            removed += 1
    return removed


def sync_daily_report(reports_dir: Path, report_date: str, report_md: str) -> Path:
    target = reports_dir / "daily" / f"{report_date}.md"
    atomic_write_text(target, report_md)
    return target


def rollback_release(site_dir: Path, target_run_id: str, *, now_utc: datetime) -> ReleaseManifest:
    """Switch manifest pointer to an existing verified release without touching history."""
    existing = load_manifest(site_dir)
    if existing is None:
        raise RollbackError("No manifest.json exists yet; cannot rollback")

    target_entry = next((r for r in existing.releases if r.run_id == target_run_id), None)
    bundle_path = site_dir / "releases" / target_run_id / "bundle.json"
    if not bundle_path.exists():
        raise RollbackError(f"Release bundle missing for run_id={target_run_id}")

    bundle_bytes = bundle_path.read_bytes()
    actual_sha = hashlib.sha256(bundle_bytes).hexdigest()
    if target_entry is not None and actual_sha != target_entry.bundle_sha256:
        raise RollbackError(
            f"SHA-256 mismatch for run_id={target_run_id}: "
            f"expected {target_entry.bundle_sha256}, got {actual_sha}"
        )

    bundle = RadarBundle.model_validate_json(bundle_bytes.decode("utf-8"))
    if target_entry is None:
        target_entry = ManifestEntry(
            run_id=bundle.run_id,
            report_date=bundle.report_date,
            as_of_utc=bundle.as_of_utc,
            publish_status=bundle.publish_status,
            bundle_path=f"releases/{bundle.run_id}/bundle.json",
            report_path=f"releases/{bundle.run_id}/report.md",
            bundle_sha256=actual_sha,
            entity_count=len(bundle.entities),
        )

    reordered = [target_entry] + [r for r in existing.releases if r.run_id != target_run_id]
    updated = ReleaseManifest(
        schema_version=1,
        current_run_id=target_run_id,
        updated_at_utc=now_utc,
        releases=reordered,
    )
    atomic_write_text(site_dir / "data" / "manifest.json", updated.model_dump_json(indent=2))
    return updated
