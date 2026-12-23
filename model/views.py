"""Lighting and camera for each picture."""
import bpy, scene


def set_up(v):
    if v[:2] in ('D:', 'B:', 'A:', 'E:', 'C:'):                             # D:left,top,width  the same crop as a photo close-up, 1280 wide
        k = v[0]; W, H = scene.SIZE[k]; n = [float(q) for q in v[2:].split(',')] if len(v) > 2 else [0, 0, W]; w = n[2]; h = w * (H / W if len(n) == 3 and w == W else .5625); scene.match_camera((n[0], n[1], n[0] + w, n[1] + h), 1280 / w, k); scene.daylight(1., 'rear' if k in 'DE' else 'front')
        cam = bpy.context.scene.camera; cam.data.dof.focus_distance = dict(A=5.6, B=6., C=4.5, D=5., E=5.)[k]; cam.data.dof.aperture_fstop = 8.; bpy.context.scene.view_settings.exposure = dict(D=-.55, B=-.2, E=-.5).get(k, 0.)
    if v.startswith('photo'):
        box = dict(photo=(1330, 560, 3911, 2012), photo_lamp=(2000, 960, 2900, 1466), photo_wheel=(1400, 1150, 2200, 2150), photo_fog=(2130, 1400, 3130, 1962), photo_corner=(1440, 690, 3000, 2130), photo_side=(1150, 1190, 2850, 2146), photo_edge=(1700, 760, 2500, 1210), photo_lip=(1900, 1560, 2700, 2010), photo_front=(1440, 690, 3810, 2023), photo_grille=(2650, 1040, 3750, 1659))[v]
        scene.match_camera(box, 1280 / (box[2] - box[0])); scene.daylight(1.)
    if v == 'studio_white': scene.studio(); scene.look((3.55, -2.35, .78), (.52, -.50, .52), 62, 1280, 800)
    if v == 'studio_red': scene.studio(); scene.recolour((.30, .006, .012), .35, .32); scene.look((3.15, -2.9, .74), (.50, -.44, .50), 92, 1600, 900)
    if v.startswith('zebra'):                                              # striped light on mirror paint: every ripple in the panels shows as a bent stripe
        w = bpy.data.worlds.new('Zebra'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; n = nt.nodes.new; tc, sp, m, c = n('ShaderNodeTexCoord'), n('ShaderNodeSeparateXYZ'), n('ShaderNodeMath'), n('ShaderNodeValToRGB'); m.operation = 'PINGPONG'; m.inputs[1].default_value = .12; c.color_ramp.elements[0].position = .056; c.color_ramp.elements[1].position = .064
        nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], m.inputs[0]); nt.links.new(m.outputs[0], c.inputs[0]); nt.links.new(c.outputs[0], nt.nodes['Background'].inputs[0]); b = bpy.data.materials['Paint'].node_tree; pr = b.nodes['Principled BSDF']; pr.inputs['Metallic'].default_value = 1; pr.inputs['Roughness'].default_value = .0; pr.inputs['Coat Weight'].default_value = 0; pr.inputs['Base Color'].default_value = (.9, .9, .9, 1)
        at = dict(zebra_side=((-1.4, -7.5, 1.35), (-1.35, 0, .72), 50), zebra_rear=((-7.4, -3.4, 1.5), (-2.9, -.25, .75), 62), zebra_front=((3.6, -5., 1.4), (-.3, -.3, .75), 50), zebra_top=((-5.5, -3., 3.6), (-1.7, 0, 1.), 45))[v]; scene.look(at[0], at[1], at[2], 1280, 720, 32.)
