"""Quickstart example for loading HarvEcho-Field10 clips and causal history windows.

Works with the Python 3.10+ standard library alone (and returns NumPy float32
arrays automatically when ``numpy`` is installed).

Examples:
    # 1) Inspect metadata and causal history indexing (no audio shards required)
    python3 examples/quickstart_load.py --split test --history 5

    # 2) Also read decoded 16 kHz mono waveforms from extracted WAV shards
    python3 examples/quickstart_load.py --split cal --audio-root ./extracted --history 5
"""

from __future__ import annotations

import argparse
import array
import csv
import wave
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
STEP_SECONDS = 3


def load_class_map(root: Path = ROOT) -> dict[int, dict[str, str]]:
    """Return mapping ``class_id -> {class_code, label_en, label_zh}``."""
    with (root / "class-map.csv").open(encoding="utf-8", newline="") as fh:
        return {int(row["class_id"]): row for row in csv.DictReader(fh)}


def load_manifest(split: str | None = None, root: Path = ROOT) -> list[dict[str, Any]]:
    """Load clip records from ``manifest.csv``, optionally filtered by split."""
    rows: list[dict[str, Any]] = []
    with (root / "manifest.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if split is not None and row["split"] != split:
                continue
            rows.append(
                {
                    "clip_id": row["clip_id"],
                    "split": row["split"],
                    "acquisition_id": row["acquisition_id"],
                    "recording_id": row["recording_id"],
                    "offset_seconds": int(row["offset_seconds"]),
                    "class_id": int(row["class_id"]),
                    "audio_path": row["audio_path"],
                    "pcm_sha256": row["pcm_sha256"],
                }
            )
    return rows


def build_temporal_index(rows: list[dict[str, Any]]) -> dict[tuple[str, int], dict[str, Any]]:
    """Index clips by ``(recording_id, offset_seconds)`` for O(1) causal lookups."""
    return {(r["recording_id"], r["offset_seconds"]): r for r in rows}


def get_causal_window(
    clip: dict[str, Any],
    temporal_index: dict[tuple[str, int], dict[str, Any]],
    num_slots: int = 5,
) -> tuple[list[dict[str, Any] | None], list[bool]]:
    """Return ``num_slots`` causal history slots ending at ``clip`` (oldest -> current).

    For ``num_slots=5`` (15 s causal horizon), offsets queried are:
    ``t - 12, t - 9, t - 6, t - 3, t`` within the same ``recording_id``.
    Missing slots (start of recording or non-contiguous gaps) are returned as
    ``None`` with ``mask[i] = False``.
    """
    rec = clip["recording_id"]
    t = clip["offset_seconds"]
    slots: list[dict[str, Any] | None] = []
    mask: list[bool] = []
    for lag in range(num_slots - 1, -1, -1):
        entry = temporal_index.get((rec, t - STEP_SECONDS * lag))
        slots.append(entry)
        mask.append(entry is not None)
    return slots, mask


def read_wav_float32(wav_path: Path) -> tuple[int, Any]:
    """Read a 16-bit mono PCM WAV file into float32 in ``[-1.0, 1.0)``."""
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        nch = wf.getnchannels()
        sw = wf.getsampwidth()
        if (nch, sw) != (1, 2):
            raise ValueError(f"Expected 16-bit mono WAV, got channels={nch}, sampwidth={sw}")
        raw = wf.readframes(wf.getnframes())

    try:
        import numpy as np  # type: ignore

        samples = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
    except ImportError:
        pcm = array.array("h")
        pcm.frombytes(raw)
        samples = [x / 32768.0 for x in pcm]
    return sr, samples


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect and load HarvEcho-Field10 clips.")
    parser.add_argument("--split", choices=("fit", "cal", "val", "test"), default="test")
    parser.add_argument("--history", type=int, default=5, help="Causal window size in 3 s clips (5 -> 15 s)")
    parser.add_argument("--audio-root", type=Path, default=None, help="Directory where WAV shards were extracted")
    parser.add_argument("--index", type=int, default=20, help="Clip index inside the selected split to inspect")
    args = parser.parse_args()

    class_map = load_class_map()
    rows = load_manifest(split=args.split)
    t_index = build_temporal_index(rows)

    acqs = sorted({r["acquisition_id"] for r in rows})
    recs = {r["recording_id"] for r in rows}
    counts = Counter(r["class_id"] for r in rows)

    print(f"Split: {args.split} | Clips: {len(rows):,} ({len(rows) * 3 / 3600:.2f} h)")
    print(f"Acquisition groups ({len(acqs)}): {', '.join(acqs)} | Recordings: {len(recs)}")
    print("Per-class clip counts:")
    for cid in range(10):
        c = class_map[cid]
        print(f"  {c['class_code']} ({c['label_en']} / {c['label_zh']}): {counts[cid]:,}")

    sample = rows[min(args.index, len(rows) - 1)]
    slots, mask = get_causal_window(sample, t_index, num_slots=args.history)
    horizon_s = args.history * STEP_SECONDS
    print(f"\nCausal {horizon_s} s window ending at {sample['clip_id']} "
          f"(recording={sample['recording_id']}, t={sample['offset_seconds']} s):")
    for idx_slot, (slot, valid) in enumerate(zip(slots, mask)):
        lag_s = -STEP_SECONDS * (args.history - 1 - idx_slot)
        if valid and slot is not None:
            meta = class_map[slot["class_id"]]
            print(f"  t{lag_s:+3d}s -> {slot['clip_id']} | {meta['class_code']} {meta['label_en']} | {slot['audio_path']}")
        else:
            print(f"  t{lag_s:+3d}s -> <GAP / masked>")

    if args.audio_root is not None:
        wav_file = args.audio_root / sample["audio_path"]
        sr, waveform = read_wav_float32(wav_file)
        n_samples = len(waveform)
        peak = max(abs(float(x)) for x in waveform) if n_samples else 0.0
        print(f"\nLoaded waveform {wav_file}: sr={sr} Hz, samples={n_samples:,}, peak={peak:.4f}")


if __name__ == "__main__":
    main()
