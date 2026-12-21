
import bpy
import math
import os
from mathutils import Vector

# ==================================
# ROBLOX AI CHARACTER GENERATOR
# ==================================

# Clean scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Output folder
os.makedirs("output", exist_ok=True)

# ==================================
# MATERIALS
# ==================================

def make_material(name, color, roughness=0.65, metallic=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True

    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic

    return mat

blue = make_material("Premium Blue Hoodie", (0.025, 0.12, 0.65))
skin = make_material("Warm Skin", (0.85, 0.57, 0.36))
black = make_material("Black Hair", (0.012, 0.009, 0.02))
white = make_material("Eyes White", (1, 1, 1))
dark = make_material("Eyes and Mouth", (0.008, 0.008, 0.012))
red = make_material("Red Sneakers", (0.8, 0.025, 0.035))
sole = make_material("Shoe Soles", (0.85, 0.85, 0.85))
gold = make_material("Gold Details", (1, 0.55, 0.04), 0.3, 0.5)
ground = make_material("Green Ground", (0.08, 0.28, 0.12))

# ==================================
# OBJECT CREATION
# ==================================

def cube(name, location, scale, mat, bevel=0.04):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale

    bpy.ops.object.transform_apply(
        location=False,
        rotation=False,
        scale=True
    )

    obj.data.materials.append(mat)

    if bevel > 0:
        mod = obj.modifiers.new("Rounded Edges", "BEVEL")
        mod.width = bevel
        mod.segments = 4

        obj.modifiers.new(
            "Weighted Normals",
            "WEIGHTED_NORMAL"
        )

    return obj

def cylinder(name, location, radius, depth, mat):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=24,
        radius=radius,
        depth=depth,
        location=location
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    return obj

# ==================================
# BODY
# ==================================

# Hoodie body
cube(
    "Hoodie Body",
    (0, 0, 1.65),
    (0.95, 0.52, 1.05),
    blue,
    0.09
)

# Hoodie pocket
cube(
    "Front Pocket",
    (0, -0.275, 1.42),
    (0.48, 0.035, 0.24),
    blue,
    0.025
)

# Hood behind head
cube(
    "Hood",
    (0, 0.24, 2.18),
    (0.7, 0.3, 0.55),
    blue,
    0.1
)

# Hoodie strings
for x in [-0.12, 0.12]:
    cylinder(
        "Hoodie String",
        (x, -0.29, 1.91),
        0.018,
        0.28,
        white
    )

# ==================================
# HEAD
# ==================================

cube(
    "Roblox Head",
    (0, 0, 2.48),
    (0.84, 0.72, 0.76),
    skin,
    0.07
)

# Hair top
cube(
    "Hair Top",
    (0, 0.015, 2.89),
    (0.9, 0.77, 0.19),
    black,
    0.06
)

# Hair sides
for x in [-0.39, 0.39]:
    cube(
        "Hair Side",
        (x, 0.02, 2.76),
        (0.13, 0.72, 0.3),
        black,
        0.035
    )

# ==================================
# FACE
# ==================================

for x in [-0.19, 0.19]:
    cube(
        "Eye White",
        (x, -0.368, 2.54),
        (0.13, 0.035, 0.16),
        white,
        0.025
    )

    cube(
        "Eye Pupil",
        (x, -0.392, 2.54),
        (0.065, 0.025, 0.095),
        dark,
        0.015
    )

# Eyebrows
for x in [-0.19, 0.19]:
    brow = cube(
        "Eyebrow",
        (x, -0.39, 2.68),
        (0.17, 0.035, 0.035),
        black,
        0.01
    )

# Smile
cube(
    "Smile",
    (0, -0.37, 2.34),
    (0.23, 0.035, 0.045),
    dark,
    0.015
)

# ==================================
# ARMS AND HANDS
# ==================================

for x in [-0.65, 0.65]:

    cube(
        "Hoodie Sleeve",
        (x, 0, 1.68),
        (0.3, 0.43, 0.85),
        blue,
        0.07
    )

    cube(
        "Hand",
        (x, -0.015, 1.17),
        (0.27, 0.32, 0.22),
        skin,
        0.04
    )

# ==================================
# LEGS AND SHOES
# ==================================

for x in [-0.25, 0.25]:

    cube(
        "Black Pants",
        (x, 0, 0.68),
        (0.36, 0.43, 0.85),
        black,
        0.035
    )

    cube(
        "Sneaker Sole",
        (x, -0.08, 0.18),
        (0.43, 0.63, 0.12),
        sole,
        0.04
    )

    cube(
        "Red Sneaker",
        (x, -0.09, 0.29),
        (0.42, 0.61, 0.22),
        red,
        0.06
    )

# Small gold hoodie logo
cube(
    "Hoodie Logo",
    (0.27, -0.302, 1.78),
    (0.12, 0.025, 0.12),
    gold,
    0.025
)

# ==================================
# ENVIRONMENT
# ==================================

cube(
    "Ground",
    (0, 0, -0.06),
    (200, 200, 0.1),
    ground,
    0
)

# ==================================
# LIGHTING
# ==================================

bpy.ops.object.light_add(
    type='AREA',
    location=(4, -5, 7)
)

key_light = bpy.context.object
key_light.data.energy = 650
key_light.data.shape = 'DISK'
key_light.data.size = 5

bpy.ops.object.light_add(
    type='AREA',
    location=(-4, -2, 4)
)

fill_light = bpy.context.object
fill_light.data.energy = 350
fill_light.data.size = 4

bpy.ops.object.light_add(
    type='AREA',
    location=(0, 4, 5)
)

back_light = bpy.context.object
back_light.data.energy = 500
back_light.data.size = 3

# ==================================
# CAMERA
# ==================================

bpy.ops.object.camera_add(
    location=(4, -8, 3.5)
)

camera = bpy.context.object

target = Vector((0, 0, 1.5))
direction = target - camera.location

camera.rotation_euler = direction.to_track_quat(
    '-Z', 'Y'
).to_euler()

camera.data.type = 'ORTHO'
camera.data.ortho_scale = 4.5

scene = bpy.context.scene
scene.camera = camera

# ==================================
# RENDER SETTINGS
# ==================================

engines = bpy.types.RenderSettings.bl_rna.properties[
    'engine'
].enum_items.keys()

if 'BLENDER_EEVEE_NEXT' in engines:
    scene.render.engine = 'BLENDER_EEVEE_NEXT'
else:
    scene.render.engine = 'BLENDER_EEVEE'

scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.resolution_percentage = 100

scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGBA'

scene.render.filepath = os.path.abspath(
    "output/roblox_character.png"
)

scene.render.film_transparent = False

# World background
world = bpy.data.worlds.new("Roblox World")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[
    "Color"
].default_value = (0.025, 0.04, 0.09, 1)

world.node_tree.nodes["Background"].inputs[
    "Strength"
].default_value = 0.5

# Quality
scene.render.image_settings.color_depth = '8'
scene.view_settings.view_transform = 'AgX'

# ==================================
# RENDER CHARACTER
# ==================================

bpy.ops.render.render(write_still=True)

print("SUCCESS: ROBLOX CHARACTER RENDERED")
print("OUTPUT: output/roblox_character.png")
