from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

from src.config.consistency import ConsistencySettings
from src.services.video_generator import ScenePrompt, VideoGenerationService, VideoSegment
from src.storage.output_store import OutputStore


@dataclass(frozen=True)
class VideoProjectResult:
    project_id: str
    segment_files: List[Path]
    manifest_file: Path
    segments: List[VideoSegment]


class VideoOrchestrator:
    """Sequences scenes and enforces style/character consistency across segments."""

    def __init__(
        self,
        generator: VideoGenerationService | None = None,
        output_store: OutputStore | None = None,
    ) -> None:
        self.generator = generator or VideoGenerationService()
        self.output_store = output_store or OutputStore()

    def build_project(
        self,
        project_id: str,
        scenes: Iterable[ScenePrompt],
        settings: ConsistencySettings,
    ) -> VideoProjectResult:
        scene_list = list(scenes)
        segment_files: List[Path] = []
        segments: List[VideoSegment] = []

        for index, scene in enumerate(scene_list):
            segment = self.generator.generate_segment(scene, settings, index)
            # Enforce global style consistency through shared settings.
            if segment.style_preset != settings.style_preset:
                raise ValueError("Style consistency violation detected")

            segment_files.append(self.output_store.write_segment(segment))
            segments.append(segment)

        manifest_file = self.output_store.write_final_manifest(project_id, segments)

        return VideoProjectResult(
            project_id=project_id,
            segment_files=segment_files,
            manifest_file=manifest_file,
            segments=segments,
        )
