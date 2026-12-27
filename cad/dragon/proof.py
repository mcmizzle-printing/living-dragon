"""Build a one-piece scale proof of the dragon master for a single bed.

Run headless:
  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
      --python cad/dragon/proof.py -- <master.stl> <out.stl> [height_mm] [z_rotation_deg]

- Imports a Z-up master in millimetres (from g3_master.py).
- Scales uniformly to height_mm (default 200).
- Rotates about Z by z_rotation_deg (default 58), the angle that minimises the
  square footprint of master v2 (212 x 212 mm at 200 mm tall).
- Puts the base on z = 0 and centres the footprint on the P2S bed at (128, 128).
"""
import math
import sys

import bpy
import numpy as np

argv = sys.argv[sys.argv.index("--") + 1:]
src, dst = argv[0], argv[1]
height = float(argv[2]) if len(argv) > 2 else 200.0
rot = float(argv[3]) if len(argv) > 3 else 58.0

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.stl_import(filepath=src, up_axis="Z", forward_axis="Y")
ob = bpy.context.selected_objects[0]
bpy.context.view_layer.objects.active = ob
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

s = height / ob.dimensions.z
ob.scale = (s, s, s)
ob.rotation_euler = (0, 0, math.radians(rot))
bpy.ops.object.transform_apply(rotation=True, scale=True)

me = ob.data
co = np.empty(len(me.vertices) * 3)
me.vertices.foreach_get("co", co)
co = co.reshape(-1, 3)
lo, hi = co.min(0), co.max(0)
co[:, 0] += 128.0 - (lo[0] + hi[0]) / 2
co[:, 1] += 128.0 - (lo[1] + hi[1]) / 2
co[:, 2] -= lo[2]
me.vertices.foreach_set("co", co.ravel())
me.update()

bpy.ops.wm.stl_export(filepath=dst, export_selected_objects=True, ascii_format=False)
lo, hi = co.min(0), co.max(0)
print(f"PROOF x {lo[0]:.1f}..{hi[0]:.1f} y {lo[1]:.1f}..{hi[1]:.1f} "
      f"z {lo[2]:.1f}..{hi[2]:.1f} mm, faces={len(me.polygons)}")
