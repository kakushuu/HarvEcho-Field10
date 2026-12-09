"""Validate a tagged HarvEcho-Field10 manifest and its downloaded WAV shards."""
import argparse
import csv
import hashlib
import io
import json
import tarfile
import wave
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPLITS = ("fit", "cal", "val", "test")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_manifest(index):
    with (ROOT / "manifest.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    expected = {}
    acquisitions, recordings = {}, {}
    offsets = defaultdict(list)
    by_split = Counter()
    labels = defaultdict(Counter)
    for row in rows:
        split, clip = row["split"], row["clip_id"]
        path = row["audio_path"]
        acq, recording = row["acquisition_id"], row["recording_id"]
        require(split in SPLITS and path == f"audio/{split}/{clip}.wav", f"Invalid path: {path}")
        require(path not in expected, f"Duplicate path: {path}")
        require(acquisitions.setdefault(acq, split) == split, f"Acquisition crosses splits: {acq}")
        require(recordings.setdefault(recording, acq) == acq, f"Recording crosses groups: {recording}")
        offset = int(row["offset_seconds"])
        require(offset >= 0, f"Invalid offset: {clip}")
        offsets[recording].append(offset)
        expected[path] = row
        by_split[split] += 1
        require(row["class_id"] in set(map(str, range(10))), f"Unknown class: {clip}")
        labels[split][row["class_id"]] += 1
    require(len(rows) == index["total_clips"], "Manifest total differs from the index")
    require(dict(by_split) == index["split_sizes"], "Split counts differ from the index")
    require(dict(Counter(acquisitions.values())) == index["acquisition_counts"], "Acquisition counts differ")
    require(dict(Counter(acquisitions[acq] for acq in recordings.values())) == index["recording_counts"],
            "Recording counts differ")
    require(dict(labels) == index["per_class_counts"], "Class counts differ")
    for recording, values in offsets.items():
        times = sorted(values)
        require(times[0] == 0 and all(b - a >= 3 for a, b in zip(times, times[1:])),
                f"Invalid timing: {recording}")
    return expected


def check_archive(path, shard, index, expected, seen):
    require(path.stat().st_size == shard["bytes"], f"Size mismatch: {path.name}")
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    require(digest.hexdigest() == shard["sha256"], f"Archive checksum mismatch: {path.name}")

    count = 0
    with tarfile.open(path, "r|gz") as archive:
        for member in archive:
            key = member.name
            require(member.isfile() and key in expected and key not in seen,
                    f"Unexpected or duplicate archive member: {key}")
            row = expected[key]
            require(row["split"] == shard["split"], f"Archive split mismatch: {key}")
            with wave.open(io.BytesIO(archive.extractfile(member).read()), "rb") as wav:
                params = (wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes())
                require(params == (index["channels"], index["bits_per_sample"] // 8,
                                   index["sample_rate"], index["frames_per_clip"]), f"Invalid waveform: {key}")
                pcm = wav.readframes(wav.getnframes())
                require(hashlib.sha256(pcm).hexdigest() == row["pcm_sha256"], f"PCM checksum mismatch: {key}")
            seen.add(key)
            count += 1
    require(count == shard["clips"], f"Archive clip count mismatch: {path.name}")
    print(f"{path.name}: verified {count:,} clips", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archives", type=Path, help="Directory containing downloaded tar.gz files")
    parser.add_argument("--split", choices=SPLITS, help="Check audio for one split")
    args = parser.parse_args()
    index = json.loads((ROOT / "release-index.json").read_text(encoding="utf-8"))
    expected = check_manifest(index)
    print(f"Manifest verified: {len(expected):,} clips across {sum(index['acquisition_counts'].values())} acquisition groups")
    if args.archives is None:
        return
    seen = set()
    for shard in index["archives"]:
        if args.split is None or shard["split"] == args.split:
            check_archive(args.archives / shard["file"], shard, index, expected, seen)
    target = {name for name, row in expected.items() if args.split is None or row["split"] == args.split}
    require(seen == target, "One or more expected clips are absent")
    print(f"Verified {len(seen):,} audio clips")


if __name__ == "__main__":
    main()
