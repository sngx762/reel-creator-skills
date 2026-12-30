# Technical workflow

## Inputs and artifacts

- raw/ original footage; do not overwrite.
- assets/ approved B-roll, graphics, optional audio plus asset-ledger.md noting rights and source.
- edit/transcript.json word timestamps, language and confidence; no keys or private audience info.
- edit/edl.json: sorted intervals of {source, start_seconds, end_seconds, output_start_seconds, reason}; output_start_seconds is cumulative prior kept duration. Times are finite, nonnegative, within source duration, with no overlapping source intervals unless deliberate. Validate each boundary against audio and visuals.
- edit/captions.srt or .ass with times in FINAL timeline, not source time. If a retained word straddles a cut, inspect rather than clipping speech.
- edit/storyboard.md: timestamp, visual, reason, asset source, narration.
- exports/preview.mp4 and final.mp4; QA report: tested checks, known gaps.

## Tool choice

Prefer existing software. `ffprobe -v error -show_format -show_streams -of json INPUT` inventories metadata; FFmpeg can cut, concatenate, reframe, overlay and encode. Use official docs when specific filter or codec options are needed (https://ffmpeg.org/documentation.html). WhisperX official source: https://github.com/m-bain/whisperX. On an Apple Silicon Mac with limited SSD space, inspect `df -h`, available Python/environment and models first; choose a CPU-compatible small/local model or existing word-timed transcript; don't assume CUDA or download gigabytes without approval. If WhisperX is unavailable, use existing whisper.cpp or other tool only if word alignment can be verified. iOS simulator capture is optional; record an actual test session rather than fabrication. Do not access or capture personal messages, passwords or secret environment variables.

## QA

Compare the original and edited transcript; check final duration against EDL. Confirm no important statement is reversed by taking words out of context. Examine the first 3 seconds, every major cut and the ending. Confirm captions are legible at mobile size, not obscured by faces or interface controls; check that all visible claims are accurate. Probe actual final video/audio streams, frame size and duration. If real audio monitoring or playback is unavailable, state that limitation and do not call it fully verified. A preview or script alone is not a finished video.

The primary sources for comparable engines:
- https://github.com/veedstudio/open-edit (agent-driven editing and optional WhisperX)
- https://github.com/m-bain/whisperX (word alignment)
- https://ffmpeg.org/documentation.html (video operations)
