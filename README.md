# ai-video-gen-faceless-software

Lightweight scaffolding for prompt-driven faceless video generation workflows.

## What was added

- `VideoGenerationService` that accepts scene prompts and returns deterministic `VideoSegment` payloads.
- Shared consistency configuration with:
  - seed control,
  - style preset/strength,
  - character consistency parameters.
- `VideoOrchestrator` that sequences scenes and enforces shared style consistency.
- Structured output persistence:
  - `outputs/intermediate/<scene_id>.json` for scene artifacts,
  - `outputs/final/<project_id>_manifest.json` for final stitched metadata.

## Quick usage

```python
from src.config import CharacterConsistency, ConsistencySettings
from src.services import ScenePrompt, VideoOrchestrator

settings = ConsistencySettings(
    seed=1234,
    style_preset="documentary",
    style_strength=0.9,
    character_profiles={
        "host": CharacterConsistency(lock_face=0.95, lock_wardrobe=0.9, lock_pose=0.75)
    },
)

scenes = [
    ScenePrompt(scene_id="scene_001", prompt="Aerial sunrise timelapse over city", duration_seconds=6, characters=[]),
    ScenePrompt(scene_id="scene_002", prompt="Host voiceover with b-roll of workflow screens", duration_seconds=8, characters=["host"]),
]

result = VideoOrchestrator().build_project(
    project_id="demo_project",
    scenes=scenes,
    settings=settings,
)

print(result.manifest_file)
```
