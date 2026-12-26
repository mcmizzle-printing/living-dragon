"""G3 step 1: turn the chosen G2 mesh into a watertight, full-size master.

Run headless:
  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
      --python cad/dragon/g3_master.py -- <in.stl> <out.stl> [height_mm] [voxel_mm] [up_axis]

- Imports the mesh into Blender's Z-up frame; the dragon faces -Y. up_axis is the
  source file's up axis: Y (default, the Hunyuan3D 2 exports) or Z (mesh 04's STL,
  already converted from GLB in Blender).
- Scales so base-to-top height is height_mm (spec R10, default 610 mm).
- Puts the base on z = 0, centred on x = y = 0.
- Voxel-remeshes at voxel_mm (default 1.0 mm) for one closed, manifold surface.
  voxel_mm = 0 skips the remesh, for a source that is already manifold; a remesh
  coarser than the scale relief would blur it.
- Writes the STL in millimetres and prints the dimensions.
"""
import sys

import bpy

argv = sys.argv[sys.argv.index("--") + 1:]
src, dst = argv[0], argv[1]
height = float(argv[2]) if len(argv) > 2 else 610.0
voxel = float(argv[3]) if len(argv) > 3 else 1.0
up = argv[4] if len(argv) > 4 else "Y"

bpy.ops.wm.read_factory_settings(use_empty=True)
if up == "Z":
    bpy.ops.wm.stl_import(filepath=src, up_axis="Z", forward_axis="Y")
else:
    bpy.ops.wm.stl_import(filepath=src, up_axis="Y", forward_axis="NEGATIVE_Z")
ob = bpy.context.selected_objects[0]
bpy.context.view_layer.objects.active = ob
# The STL importer stores the Y-up to Z-up conversion as an object rotation, and
# ob.dimensions is measured in local axes, so bake the rotation in first.
bpy.ops.object.transform_apply(rotation=True)

s = height / ob.dimensions.z
ob.scale = (s, s, s)
bpy.ops.object.transform_apply(scale=True)
bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
ob.location = (0, 0, ob.dimensions.z / 2)
bpy.ops.object.transform_apply(location=True)

before = len(ob.data.polygons)
if voxel > 0:
    mod = ob.modifiers.new("remesh", "REMESH")
    mod.mode = "VOXEL"
    mod.voxel_size = voxel
    mod.adaptivity = 0.0
    mod.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=mod.name)

# Triangulate so the STL faces match Blender's.
tri = ob.modifiers.new("tri", "TRIANGULATE")
bpy.ops.object.modifier_apply(modifier=tri.name)

bpy.ops.wm.stl_export(filepath=dst, export_selected_objects=True, ascii_format=False)
d = ob.dimensions
print(f"MASTER faces_in={before} faces_out={len(ob.data.polygons)} "
      f"width_x={d.x:.1f} depth_y={d.y:.1f} height_z={d.z:.1f} mm")
