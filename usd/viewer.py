"""
Server Room USD Scene Viewer
Validates and displays scene hierarchy.
Requires: pip install usd-core
"""

from pxr import Usd, UsdGeom, UsdLux, UsdShade
import sys
import os


def print_hierarchy(prim, depth=0):
    indent = "  " * depth
    type_name = prim.GetTypeName() or "Scope"

    info = f"{indent}{prim.GetName()} [{type_name}]"

    if prim.GetTypeName() == "Mesh":
        mesh = UsdGeom.Mesh(prim)
        points = mesh.GetPointsAttr().Get()
        if points:
            info += f" ({len(points)} vertices)"

    if prim.GetTypeName() in ("RectLight", "DomeLight"):
        info += " (light source)"

    if prim.GetTypeName() == "Camera":
        info += " (camera)"

    desc = prim.GetAttribute("userProperties:description")
    if desc and desc.Get():
        info += f' - "{desc.Get()}"'

    print(info)

    for child in prim.GetChildren():
        print_hierarchy(child, depth + 1)


def validate_scene(stage):
    errors = []
    warnings = []

    mesh_count = 0
    light_count = 0
    material_count = 0
    camera_count = 0

    for prim in stage.Traverse():
        if prim.GetTypeName() == "Mesh":
            mesh_count += 1
            mesh = UsdGeom.Mesh(prim)
            points = mesh.GetPointsAttr().Get()
            if not points or len(points) == 0:
                errors.append(f"Mesh {prim.GetPath()} has no points")
            face_counts = mesh.GetFaceVertexCountsAttr().Get()
            if not face_counts:
                errors.append(f"Mesh {prim.GetPath()} has no face vertex counts")

        elif prim.GetTypeName() in ("RectLight", "DomeLight", "SphereLight"):
            light_count += 1

        elif prim.GetTypeName() == "Material":
            material_count += 1

        elif prim.GetTypeName() == "Camera":
            camera_count += 1

    print(f"\nScene Statistics:")
    print(f"  Meshes:    {mesh_count}")
    print(f"  Lights:    {light_count}")
    print(f"  Materials: {material_count}")
    print(f"  Cameras:   {camera_count}")

    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  [ERROR] {e}")
    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")
    if not errors and not warnings:
        print("\nValidation: PASSED")

    return len(errors) == 0


def main():
    scene_path = sys.argv[1] if len(sys.argv) > 1 else "server_room.usda"

    if not os.path.exists(scene_path):
        print(f"Error: File not found: {scene_path}")
        sys.exit(1)

    print(f"Loading scene: {scene_path}")
    stage = Usd.Stage.Open(scene_path)

    if not stage:
        print("Error: Failed to open stage")
        sys.exit(1)

    print(f"Up Axis: {UsdGeom.GetStageUpAxis(stage)}")
    print(f"Meters Per Unit: {UsdGeom.GetStageMetersPerUnit(stage)}")
    print()

    root = stage.GetDefaultPrim()
    if root:
        print(f"Scene Hierarchy ({root.GetName()}):")
        print("-" * 60)
        print_hierarchy(root)
    else:
        print("No default prim set, showing all root prims:")
        for prim in stage.GetPseudoRoot().GetChildren():
            print_hierarchy(prim)

    validate_scene(stage)


if __name__ == "__main__":
    main()
