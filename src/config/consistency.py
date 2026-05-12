from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict


@dataclass(frozen=True)
class CharacterConsistency:
    """Controls how strongly a character should remain visually stable across scenes."""

    lock_face: float = 0.9
    lock_wardrobe: float = 0.8
    lock_pose: float = 0.6


@dataclass(frozen=True)
class ConsistencySettings:
    """Shared settings used by all generation services and orchestration logic."""

    seed: int = 42
    style_preset: str = "cinematic"
    style_strength: float = 0.85
    character_profiles: Dict[str, CharacterConsistency] = field(default_factory=dict)

    def character(self, character_id: str) -> CharacterConsistency:
        """Get the configured consistency profile for a character, or defaults."""

        return self.character_profiles.get(character_id, CharacterConsistency())
