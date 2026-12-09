# HarvEcho-Field10

HarvEcho-Field10 is a field acoustic benchmark for recognizing ten combine harvester operating regimes from a single audio channel. It contains 56,897 non-overlapping 3 s clips (47.4 h) from 11 acquisition groups and 212 source recordings. Audio is mono, 16 kHz, signed 16-bit PCM in WAV format.

## Availability

Version 1.0.0 provides the 56,897 original audio clips in 12 compressed shards. The WAV containers and file names were standardized for release. The underlying 16-bit PCM samples are unchanged. Some recordings contain incidental background speech. The manifest describes all clips and fixed splits. [Versioned download](https://github.com/kakushuu/HarvEcho-Field10/releases/tag/v1.0.0)

## Data and splits

| Split | Clips | Acquisition groups | Source recordings | Role |
| --- | ---: | ---: | ---: | --- |
| Fit | 30,610 | 6 | 119 | Model fitting and transition estimation |
| Cal | 4,751 | 1 | 14 | Checkpoint selection and temperature fitting |
| Val | 10,260 | 2 | 39 | Design validation |
| Test | 11,276 | 2 | 40 | Final evaluation |
| Total | 56,897 | 11 | 212 | |

Acquisition groups and source recordings are disjoint across splits. Labels were aligned from the source campaign's synchronized annotations. The audio windows were taken from contiguous single-label runs. Short remainders and the source taxonomy's eleventh class were excluded.

## Files

- `class-map.csv` gives the ten class IDs and English and Chinese names.
- `manifest.csv` gives the clip label, split, acquisition group, recording, relative offset, WAV path, and PCM SHA-256 for each clip.
- `release-index.json` gives class counts, archive membership by split, sizes, and SHA-256 checksums.
- `verify_dataset.py` validates the manifest and checks archive integrity, PCM hashes, and audio format. Python 3.10+ and the standard library suffice.

Download the manifest and audio shards from the same tagged release. After downloading the Cal archive to `downloads/`, run:

```bash
python3 verify_dataset.py --split cal --archives downloads
```

A successful check covers all archived clips for the selected split. Omit `--split` to check all four splits. Extract the verified archives into the same directory to get the paths in the manifest.

## Temporal indexing

Use `(recording_id, offset_seconds)` to look up audio history. For a lag of `k` clips and a current offset of `t`, look for offset `t - 3*k` in the same recording. Treat missing offsets as gaps. The first released clip of each recording has offset zero. Clip, acquisition, and recording identifiers have been replaced with release identifiers. The release schema omits absolute collection times, original file names, video, and GNSS data.

## Provenance and citation

The field recordings are derived from the collection reported in Guo, Pan and Zhai (2026), *TIM: Trajectory-image-audio multimodal learning for agricultural machinery trajectory time-series classification*. HarvEcho-Field10 defines the separate ten-regime audio benchmark and its four acquisition-disjoint splits. [Source campaign paper](https://doi.org/10.1007/s10707-026-00586-y)

Cite this repository at the version used and the source campaign paper. The HarvEcho companion manuscript is in preparation. A dataset DOI and reuse license have yet to be recorded here. For inquiries about data reuse, use the repository contact.
