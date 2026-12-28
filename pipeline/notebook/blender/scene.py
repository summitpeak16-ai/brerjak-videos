"""Blender (bpy) scene: top-down orthographic shot of a walnut desk with a spiral notebook in warm, low sunlight.
Renders bg_blender.png (the full scene) and lightmap.png (the page lit, plain white) once; the 2D pipeline then
draws the ink, the hand and the pen on top. 1 Blender unit = 100 px, image y grows downward = -Y in Blender.
python3 scene.py <texture_dir> <out_dir> [samples]"""
import sys, math, bpy
TEX, OUT = sys.argv[1], sys.argv[2]
SAMPLES = int(sys.argv[3]) if len(sys.argv) > 3 else 48
W, HGT = 1080, 1920
PX0, PY0, PX1, PY1 = 78, 150, 1012, 1660
def X(px): return px / 100.0
def Y(py): return -py / 100.0

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, HGT
sc.render.film_transparent = False
sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = -0.25
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.80, 0.80, 0.84, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.85

def mat_image(name, path, rough=0.5, spec=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(path)
    nt.links.new(tx.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = spec
    return m
def mat_color(name, rgb, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    return m

def plane(x0, y0, x1, y1, z, mat, sub=0):
    bpy.ops.mesh.primitive_plane_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, z))
    o = bpy.context.object; o.scale = (abs(x1 - x0), abs(y1 - y0), 1)
    bpy.ops.object.transform_apply(scale=True)
    if sub:
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.subdivide(number_cuts=sub); bpy.ops.object.mode_set(mode="OBJECT")
    o.data.materials.append(mat); return o

# desk (covers the frame and beyond so shadows land on wood)
desk = plane(X(-300), Y(-300), X(W + 300), Y(HGT + 300), 0, mat_image("desk", f"{TEX}/desk.png", 0.42, 0.45))
# UVs: map the frame area exactly to the texture
for poly in desk.data.polygons:
    for li in poly.loop_indices:
        v = desk.data.vertices[desk.data.loops[li].vertex_index].co
        desk.data.uv_layers.active.data[li].uv = ((v.x * 100) / W, 1 + (v.y * 100) / HGT)
desk.data.materials[0].node_tree.nodes["Image Texture"].extension = "EXTEND"
# notebook: back cover, page stack, top page (gently curled at the free edge)
plane(X(PX0 - 6), Y(PY0 - 8), X(PX1 + 10), Y(PY1 + 12), 0.012, mat_color("cover", (0.16, 0.15, 0.15), 0.6))
stack = mat_color("stack", (0.86, 0.85, 0.81), 0.8)
for k, dz in enumerate((0.025, 0.040, 0.055)):
    plane(X(PX0 + 2 - k), Y(PY0 + 2 - k), X(PX1 + 4 - k), Y(PY1 + 5 - k), dz, stack)
paper = mat_image("paper", f"{TEX}/paper.png", 0.85, 0.15)
page = plane(X(PX0), Y(PY0), X(PX1), Y(PY1), 0.07, paper, sub=24)
for v in page.data.vertices:
    u = (v.co.x - X(PX0)) / (X(PX1) - X(PX0)); w_ = (Y(PY0) - v.co.y) / (Y(PY0) - Y(PY1))
    v.co.z += 0.06 * (u ** 4) + 0.025 * math.sin(w_ * math.pi) * u + 0.02 * (1 - u) ** 6
for poly in page.data.polygons:
    for li in poly.loop_indices:
        v = page.data.vertices[page.data.loops[li].vertex_index].co
        page.data.uv_layers.active.data[li].uv = ((v.x - X(PX0)) / (X(PX1) - X(PX0)), (v.y - Y(PY1)) / (Y(PY0) - Y(PY1)))
bpy.ops.object.shade_smooth()
# metal spiral binding
metal = mat_color("metal", (0.78, 0.79, 0.82), 0.28, 1.0)
yy = PY0 + 30
while yy < PY1 - 20:
    bpy.ops.mesh.primitive_torus_add(major_radius=0.24, minor_radius=0.032, location=(X(PX0 + 2), Y(yy), 0.07),
                                     rotation=(math.radians(90), 0, math.radians(8)), major_segments=32, minor_segments=10)
    o = bpy.context.object; o.data.materials.append(metal); bpy.ops.object.shade_smooth()
    yy += 44
# warm low sun from the upper left + a window-frame blocker that throws a soft shadow band over the top-left corner
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(38), math.radians(-22), math.radians(-35)))
sun = bpy.context.object.data; sun.energy = 2.3; sun.angle = math.radians(4.5); sun.color = (1.0, 0.86, 0.68)
blk = mat_color("blk", (0, 0, 0), 1.0)
bpy.ops.mesh.primitive_plane_add(size=1, location=(X(-420), Y(60), 6.0), rotation=(0, 0, math.radians(34)))
b = bpy.context.object; b.scale = (6.0, 12.0, 1); b.data.materials.append(blk)
b.visible_camera = False
# camera: orthographic, straight down, framing exactly 1080 x 1920 px
bpy.ops.object.camera_add(location=(X(W / 2), Y(HGT / 2), 30), rotation=(0, 0, 0))
cam = bpy.context.object; cam.data.type = "ORTHO"; cam.data.ortho_scale = HGT / 100.0
sc.camera = cam
sc.render.filepath = f"{OUT}/bg_blender.png"; bpy.ops.render.render(write_still=True)
# lighting-only pass of the page (plain white paper) -> multiply the 2D ink by it so ink sits in the same light
nt = paper.node_tree; bsdf = nt.nodes["Principled BSDF"]
for l in list(bsdf.inputs["Base Color"].links): nt.links.remove(l)
bsdf.inputs["Base Color"].default_value = (1, 1, 1, 1)
sc.render.filepath = f"{OUT}/lightmap.png"; bpy.ops.render.render(write_still=True)
print("done")
