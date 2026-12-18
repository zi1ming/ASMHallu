from __future__ import annotations


def _stream_from_path(sample: dict) -> str:
    task = (sample.get("source_task_label") or "").lower()
    path = " ".join([
        (sample.get("media") or {}).get("video_path") or "",
        (sample.get("media") or {}).get("audio_path") or "",
    ]).lower()
    if "language" in path:
        return "language"
    if "ignore_audio" in path or "audio-driven video" in task:
        return "video"
    if "ignore_visual" in path or "video-driven audio" in task:
        return "audio"
    return "both"


def relevant_stream(sample: dict) -> str:
    intent = (sample.get("question_intent") or "").upper()
    if intent == "AUDIO_OBSERVATION_QUERY":
        return "audio"
    if intent == "VISUAL_OBSERVATION_QUERY":
        return "video"
    asked = (sample.get("relevant_modality") or "").strip().lower()
    if asked in ("audio", "video", "both", "language"):
        return asked
    return _stream_from_path(sample)
