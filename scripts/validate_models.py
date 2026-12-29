#!/usr/bin/env python3

from pathlib import Path
import sys

try:
    from pygltflib import GLTF2
except ImportError:
    print("ERROR: pygltflib is not installed.")
    print("Install with: python -m pip install pygltflib")
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "assets" / "characters" / "models"
EXTENSIONS = {".glb", ".gltf"}

def inspect_model(path):
    print(f"\nFILE: {path.name}")
    print(f"SIZE: {path.stat().st_size:,} bytes")

    try:
        model = GLTF2().load(str(path))

        scenes = len(model.scenes or [])
        nodes = len(model.nodes or [])
        meshes = len(model.meshes or [])
        materials = len(model.materials or [])
        textures = len(model.textures or [])
        animations = len(model.animations or [])

        print("STATUS: READABLE")
        print(f"Scenes: {scenes}")
        print(f"Nodes: {nodes}")
        print(f"Meshes: {meshes}")
        print(f"Materials: {materials}")
        print(f"Textures: {textures}")
        print(f"Animations: {animations}")

        if meshes == 0:
            print("WARNING: No mesh objects found.")
        if nodes == 0:
            print("WARNING: No scene nodes found.")

    except Exception as exc:
        print("STATUS: INVALID OR UNREADABLE")
        print(f"DETAIL: {exc}")

def main():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted(
        p for p in MODEL_DIR.rglob("*")
        if p.is_file() and p.suffix.lower() in EXTENSIONS
    )

    print("===== MAFIA CITY SUDAN MODEL INSPECTOR =====")
    print(f"Directory: {MODEL_DIR}")
    print(f"Models found: {len(files)}")

    if not files:
        print("No GLB/GLTF models yet.")
        return

    for path in files:
        inspect_model(path)

if __name__ == "__main__":
    main()
