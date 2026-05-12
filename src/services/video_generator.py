from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Dict, List

from src.config.consistency import CharacterConsistency, ConsistencySettings


@dataclass(frozen=True)
class ScenePrompt:
    scene_id: str
    prompt: str
    duration_seconds: int
    characters: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class VideoSegment:
    scene_id: str
    prompt: str
    duration_seconds: int
    model: str
    applied_seed: int
    style_preset: str
    style_strength: float
    character_consistency: Dict[str, CharacterConsistency]


class VideoGenerationService:
    """Deterministic video segment generation facade.

    This service models how prompts become segments while applying shared
    consistency controls.
    """

    def __init__(self, model: str = "veo-sim-v1") -> None:
        self.model = model

    def generate_segment(
        self,
        prompt: ScenePrompt,
        settings: ConsistencySettings,
        scene_index: int,
    ) -> VideoSegment:
        """Generate a segment payload for one scene prompt."""

        seed_hash = hashlib.sha256(f"{settings.seed}:{prompt.scene_id}".encode("utf-8")).hexdigest()
        applied_seed = int(seed_hash[:8], 16) + scene_index

        consistency = {
            character_id: settings.character(character_id)
            for character_id in prompt.characters
        }

        return VideoSegment(
            scene_id=prompt.scene_id,
            prompt=prompt.prompt,
            duration_seconds=prompt.duration_seconds,
            model=self.model,
            applied_seed=applied_seed,
            style_preset=settings.style_preset,
            style_strength=settings.style_strength,
            character_consistency=consistency,
        )
