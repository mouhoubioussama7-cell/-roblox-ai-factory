import bpy
import math
from mathutils import Quaternion

# Clear scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Materials
def material(name, color, metallic=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.metallic = metallic
    return mat

blue = material("Blue Hoodie", (0.025, 0.12, 0.8))
skin = material("Skin", (0.9, 0.65, 0.42))
black = material("Black", (0.015, 0.015, 0.025))
white = material("White", (1, 1, 1))
red = material("Red", (0.8, 0.02, 0.03))

def cube(name, location, scale, mat, bevel=0.04):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)

    if bevel:
        mod = obj.modifiers.new("Smooth Edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        obj.modifiers.new("Weighted Normals", "WEIGHTED_NORMAL")

    return obj

# Body
cube("Torso", (0, 0, 1.65), (0.9, 0.48, 1.0), blue)
cube("Head", (0, 0, 2.45), (0.82, 0.72, 0.75), skin)
cube("Hair", (0, 0, 2.84), (0.85, 0.74, 0.18), black)

# Face: eyes and smile
for x in [-0.19, 0.19]:
    cube("Eye", (x, -0.371, 2.53), (0.10, 0.035, 0.12), white, 0.015)
    cube("Pupil", (x, -0.395, 2.53), (0.045, 0.025, 0.07), black, 0.01)

cube("Smile", (0, -0.38, 2.30), (0.22, 0.03, 0.045), black, 0.01)

# Arms
for x in [-0.62, 0.62]:
    cube("Arm", (x, 0, 1.7), (0.27, 0.38, 0.9), blue)

# Hands
for x in [-0.62, 0.62]:
    cube("Hand", (x, 0, 1.19), (0.25, 0.3, 0.22), skin)

# Legs and shoes
for x in [-0.24, 0.24]:
    cube("Leg", (x, 0, 0.72), (0.34, 0.4, 0.8), black)
    cube("Shoe", (x, -0.09, 0.20), (0.38, 0.58, 0.25), red)

# Floor
floor_mat = material("Floor", (0.12, 0.35, 0.12))
cube("Floor", (0, 0, 0.02), (200, 200, 0.1), floor_mat, 0)

# Lighting
bpy.ops.object.light_add(type='AREA', location=(4, -5, 7))
light = bpy.context.object
light.data.energy = 500
light.data.shape = 'DISK'
light.data.size = 5

# Camera
bpy.ops.object.camera_add(location=(4, -7, 3.3))
camera = bpy.context.object
direction = Vector((0, 0, 1.5)) - camera.location
camera.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()

scene = bpy.context.scene
scene.camera = camera
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = '/tmp/roblox_character.png'

# World
scene.world.color = (0.12, 0.12, 0.12)

# Render
bpy.ops.render.render(write_still=True)
print("ROBLOX CHARACTER CREATED!")
