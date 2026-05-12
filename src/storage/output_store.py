from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Iterable

from src.services.video_generator import VideoSegment


class OutputStore:
    """Persists intermediate artifacts and stitched outputs in outputs/."""

    def __init__(self, base_dir: Path | str = "outputs") -> None:
        self.base_dir = Path(base_dir)
        self.intermediate_dir = self.base_dir / "intermediate"
        self.final_dir = self.base_dir / "final"

    def initialize(self) -> None:
        self.intermediate_dir.mkdir(parents=True, exist_ok=True)
        self.final_dir.mkdir(parents=True, exist_ok=True)

    def write_segment(self, segment: VideoSegment) -> Path:
        self.initialize()
        path = self.intermediate_dir / f"{segment.scene_id}.json"
        path.write_text(json.dumps(asdict(segment), indent=2), encoding="utf-8")
        return path

    def write_final_manifest(self, project_id: str, segments: Iterable[VideoSegment]) -> Path:
        self.initialize()
        path = self.final_dir / f"{project_id}_manifest.json"
        payload = {
            "project_id": project_id,
            "segments": [asdict(segment) for segment in segments],
        }
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return path
