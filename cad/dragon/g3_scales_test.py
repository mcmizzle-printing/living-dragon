"""G3 experiment: press a scale pattern into the master's body (look test only).

Run headless:
  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
      --python cad/dragon/g3_scales_test.py -- <master.stl> <out.stl> [cell_mm] [depth_mm]

Uses Blender's 3D Voronoi texture (F2 - F1 distance, which is low at cell
borders) as a displacement along the normal, so every cell becomes a raised
plate with a groove around it. A crude position mask keeps the pattern off the
wing membranes and the basin and rocks. This is a look test, not the final
scale layout: real scales would need direction and size grading.
"""
import sys

import bpy

argv = sys.argv[sys.argv.index("--") + 1:]
src, dst = argv[0], argv[1]
cell = float(argv[2]) if len(argv) > 2 else 14.0
depth = float(argv[3]) if len(argv) > 3 else 1.5

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.stl_import(filepath=src)
ob = bpy.context.selected_objects[0]
bpy.context.view_layer.objects.active = ob
me = ob.data

# Mask: 1 on the body, 0 on the wing membranes and the base.
vg = ob.vertex_groups.new(name="body")
body = []
for v in me.vertices:
    x, y, z = v.co
    in_base = z < 95.0                                  # basin rim, soil, rocks
    in_wing = abs(x) > 105.0 and z > 230.0              # spread wing membranes
    if not (in_base or in_wing):
        body.append(v.index)
vg.add(body, 1.0, "REPLACE")

tex = bpy.data.textures.new("scales", type="VORONOI")
tex.distance_metric = "DISTANCE"
tex.color_mode = "INTENSITY"
tex.weight_1 = -1.0
tex.weight_2 = 1.0
tex.noise_scale = cell
tex.noise_intensity = 1.0
tex.contrast = 1.6

mod = ob.modifiers.new("scales", "DISPLACE")
mod.texture = tex
mod.texture_coords = "LOCAL"
mod.direction = "NORMAL"
mod.strength = depth
mod.mid_level = 0.0
mod.vertex_group = "body"
bpy.ops.object.modifier_apply(modifier=mod.name)

bpy.ops.wm.stl_export(filepath=dst, export_selected_objects=True)
print(f"SCALES masked_verts={len(body)} of {len(me.vertices)} cell={cell} depth={depth}")
