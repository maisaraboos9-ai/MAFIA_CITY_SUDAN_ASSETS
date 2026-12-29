# MAFIA CITY SUDAN ASSETS

Free and open-source character asset preparation pipeline
for the MAFIA CITY SUDAN Godot project.

## Goals
- Inspect GLB and GLTF character models.
- Prepare and validate 3D assets.
- Preserve the four approved character references.
- Keep private reference photographs out of this public repository.
- Use free tools and workflows.

## Model directory
`assets/characters/models/`

## Inspector
Run:

`python scripts/validate_models.py`

This tool checks whether GLB/GLTF files can be read and reports
their scenes, nodes, meshes, materials, textures and animations.

It does not generate 3D characters from photographs.
