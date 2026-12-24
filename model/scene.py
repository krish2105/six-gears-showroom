"""Materials, daylight and the camera that matches the photo."""
from kit import *
from skin import CAM, SIZE
from solve import rot
import os


def mat(name, color, rough, metal=0., **k):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    for key, v in k.items(): b.inputs[key.replace('_', ' ')].default_value = v
    return m


def bumpy(m, scale, dist, strength=1., coat=False, detail=2., coords='Object', stretch=(1, 1, 1)):
    nt = m.node_tree; n = nt.nodes.new; b = nt.nodes['Principled BSDF']; tc, mp, t, bp = n('ShaderNodeTexCoord'), n('ShaderNodeMapping'), n('ShaderNodeTexNoise'), n('ShaderNodeBump')
    mp.inputs['Scale'].default_value = stretch; t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = detail; bp.inputs['Distance'].default_value = dist; bp.inputs['Strength'].default_value = strength
    nt.links.new(tc.outputs[coords], mp.inputs[0]); nt.links.new(mp.outputs[0], t.inputs['Vector']); nt.links.new(t.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Coat Normal' if coat else 'Normal']); return m


def materials():
    M = dict(paint=mat('Paint', (.78, .785, .785), .5, 0., Coat_Weight=1., Coat_Roughness=.02, Coat_IOR=1.6, Specular_IOR_Level=.3),
             gloss=mat('Gloss_Black', (.006, .006, .007), .25, 0., Coat_Weight=1., Coat_Roughness=.02, Coat_IOR=1.36, Specular_IOR_Level=.25), satin=mat('Satin_Black', (.028, .028, .030), .42), dark=mat('Inner_Black', (.006, .006, .006), .8),
             chrome=mat('Chrome', (.86, .87, .88), .045, 1.), silver=mat('Machined', (.93, .92, .90), .46, 1., Coat_Weight=.5, Coat_Roughness=.10), black_metal=mat('Wheel_Black', (.012, .012, .013), .30, .2, Coat_Weight=.8, Coat_Roughness=.06),
             rubber=mat('Tyre', (.040, .040, .043), .62), disc=mat('Disc', (.42, .41, .40), .30, 1.), cast=mat('Cast', (.24, .24, .24), .55, .8), housing=mat('Lamp_Black', (.010, .010, .012), .22, 0., Coat_Weight=.6, Coat_Roughness=.06), reflector=mat('Reflector', (.90, .91, .92), .07, 1.),
             guide=mat('Light_Guide', (.50, .52, .55), .18, 0., Coat_Weight=.6, Emission_Color=(.86, .93, 1., 1), Emission_Strength=.10), frost=mat('Projector_Lens', (.80, .82, .84), .12, 0., Transmission_Weight=.35, IOR=1.45, Coat_Weight=1., Emission_Color=(.9, .95, 1., 1), Emission_Strength=.12), plate=mat('Plate', (.60, .60, .60), .38), liner=mat('Liner', (.010, .010, .010), .9), bolt=mat('Bolt', (.30, .30, .31), .35, 1.))
    M['piano'] = mat('Piano_Black', (.007, .007, .008), .30, 0., Coat_Weight=1., Coat_Roughness=.03, Coat_IOR=1.36, Specular_IOR_Level=.25)
    M['brow'] = mat('Satin_Aluminium', (.72, .73, .74), .24, 1.)
    M['grey'] = mat('Satin_Grey', (.075, .076, .078), .40)
    M['glass'] = mat('Side_Glass', (.012, .014, .015), .02, 0., Coat_Weight=1., Coat_Roughness=.0)
    M.update(tail_red=mat('Tail_Red', (.16, .004, .006), .34, 0., Coat_Weight=.2, Coat_Roughness=.2, Specular_IOR_Level=.25), tail_grey=mat('Tail_Grey', (.20, .195, .19), .34, .2, Coat_Weight=.2, Coat_Roughness=.2), turn=mat('Turn_Lamp', (.30, .29, .27), .30, .3, Coat_Weight=.2, Coat_Roughness=.2), back_lamp=mat('Back_Lamp', (.32, .32, .33), .28, .4, Coat_Weight=.2, Coat_Roughness=.2), tail_smoke=mat('Tail_Smoke', (.050, .052, .056), .22, .3, Coat_Weight=.6, Coat_Roughness=.05), reflector_red=mat('Reflector_Red', (.10, .004, .006), .20, 0., Coat_Weight=1., Coat_Roughness=.03), mirror_glass=mat('Mirror_Glass', (.62, .65, .68), .02, 1.))
    M['bright'] = mat('Bright_Bar', (.90, .90, .89), .13, 1.)
    M['trim'] = mat('Window_Trim', (.010, .010, .011), .46, 0., Specular_IOR_Level=.22)
    M['gap'] = mat('Gap', (.012, .012, .012), .6)
    M.update(lens_dark=mat('Lens_Dark', (.02, .022, .026), .02, 0., Coat_Weight=1., Coat_Roughness=.0), smoke=mat('Smoked_Metal', (.32, .33, .34), .28, .9), facet=mat('Fog_Reflector', (.88, .89, .90), .10, 1.), screen=mat('Windscreen_Glass', (.012, .014, .015), .02, 0., Coat_Weight=1., Coat_Roughness=.0))
    bumpy(M['facet'], 60, .010, 1., detail=0.)
    bumpy(M['paint'], 230, .000006, .5, coat=True); bumpy(M['rubber'], 900, .00025, .35); bumpy(M['satin'], 1600, .00006, .5); bumpy(M['liner'], 300, .002, .6)
    g = bpy.data.materials.get('Clear')
    if not g:                                                       # clear covers: what is behind stays visible, reflections sit on top
        g = bpy.data.materials.new('Clear'); g.use_nodes = True; nt = g.node_tree; nt.nodes.clear(); n = nt.nodes.new
        out, mix, tr, gl, fr = n('ShaderNodeOutputMaterial'), n('ShaderNodeMixShader'), n('ShaderNodeBsdfTransparent'), n('ShaderNodeBsdfGlossy'), n('ShaderNodeFresnel')
        tr.inputs[0].default_value = (.93, .94, .95, 1); gl.inputs['Roughness'].default_value = .012; fr.inputs['IOR'].default_value = 1.38
        ge, no, mu = n('ShaderNodeNewGeometry'), n('ShaderNodeMath'), n('ShaderNodeMath'); no.operation = 'SUBTRACT'; no.inputs[0].default_value = 1; mu.operation = 'MULTIPLY'; nt.links.new(ge.outputs['Backfacing'], no.inputs[1]); nt.links.new(no.outputs[0], mu.inputs[0]); nt.links.new(fr.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], mix.inputs[0]); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(gl.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs[0])
    M['clear'] = g; h = bpy.data.materials.get('Tail_Cover')
    if not h: h = g.copy(); h.name = 'Tail_Cover'; [setattr(n.inputs[0], 'default_value', (.62, .60, .61, 1)) for n in h.node_tree.nodes if n.type == 'BSDF_TRANSPARENT']
    M['tail_cover'] = h
    for key, name, tint in (('window', 'Window_Glass', (.40, .44, .43)), ('windscreen', 'Windscreen_Clear', (.70, .75, .73))):
        w = bpy.data.materials.get(name)
        if not w:
            w = g.copy(); w.name = name
            for n in w.node_tree.nodes:
                if n.type == 'BSDF_TRANSPARENT': n.inputs[0].default_value = (*tint, 1)
                if n.type == 'FRESNEL': n.inputs['IOR'].default_value = 1.52
                if n.type == 'BSDF_GLOSSY': n.inputs['Roughness'].default_value = .004
        M[key] = w
    M.update(exhaust=mat('Exhaust_Steel', (.30, .275, .25), .38, 1.), spring=mat('Spring_Black', (.018, .018, .020), .35, 0., Coat_Weight=.5, Coat_Roughness=.15))
    # ---- cabin and engine bay (names are shared with the live 3D view)
    M.update(seat_outer=mat('Seat_Outer', (.030, .029, .030), .46, 0., Specular_IOR_Level=.42), seat_centre=mat('Seat_Centre', (.56, .50, .40), .55, 0., Specular_IOR_Level=.36), seat_side=mat('Seat_Side', (.56, .50, .40), .55, 0., Specular_IOR_Level=.36), piping=mat('Piping', (.050, .050, .054), .5), stitch=mat('Stitch', (.42, .41, .39), .8), soft_black=mat('Soft_Black', (.022, .022, .023), .60, 0., Specular_IOR_Level=.40), cream=mat('Soft_Cream', (.60, .54, .44), .58, 0., Specular_IOR_Level=.40),
             decor=mat('Decor', (.50, .47, .42), .34, .55), silver_edge=mat('Satin_Silver', (.62, .63, .64), .26, 1.), leather=mat('Wheel_Leather', (.024, .024, .025), .50, 0., Specular_IOR_Level=.42), plastic=mat('Plastic_Black', (.020, .020, .021), .52), metal=mat('Seat_Metal', (.10, .10, .105), .45, .8), buckle=mat('Buckle_Red', (.50, .012, .012), .35), belt=mat('Belt', (.018, .018, .019), .75), carpet=mat('Carpet', (.022, .022, .024), .95), mat_=mat('Rubber_Mat', (.018, .018, .019), .55), roof=mat('Headliner', (.60, .56, .48), .92), dash_grey=mat('Dash_Grey', (.060, .060, .062), .38, .3), vent=mat('Vent_Dark', (.010, .010, .011), .45), ink=mat('Switch_Ink', (.72, .73, .74), .6), screen_main=mat('Screen_Main', (.004, .004, .005), .10, 0., Coat_Weight=1.), screen_cluster=mat('Screen_Cluster', (.004, .004, .005), .16, 0., Coat_Weight=.6), screen_climate=mat('Screen_Climate', (.006, .006, .007), .10, 0., Coat_Weight=1.), seal=mat('Seal_Rubber', (.016, .016, .017), .62), mesh=mat('Speaker_Mesh', (.020, .020, .021), .55), mesh_dark=mat('Speaker_Dark', (.016, .016, .017), .6), cabin_mirror=mat('Cabin_Mirror', (.86, .87, .88), .015, 1.), lamp_lens=mat('Roof_Lens', (.80, .80, .78), .25), felt=mat('Felt', (.036, .036, .038), .95), strip_grey=mat('Plastic_Grey', (.13, .13, .135), .6), engine_black=mat('Engine_Black', (.022, .022, .023), .46), alloy=mat('Alloy_Cast', (.30, .30, .30), .52, .85), hose=mat('Hose_Rubber', (.015, .015, .016), .5), bottle=mat('Bottle_White', (.66, .67, .64), .38), bottle_amber=mat('Bottle_Amber', (.62, .50, .22), .38), coolant=mat('Coolant_Pink', (.60, .16, .22), .4), blue_cap=mat('Cap_Blue', (.045, .19, .62), .42), orange=mat('Orange_Plastic', (.78, .20, .02), .4), yellow=mat('Label_Yellow', (.80, .52, .02), .5), label=mat('Label_White', (.72, .72, .70), .5), glow=mat('Ambient_Glow', (.6, .6, .6), .4, 0., Emission_Color=(1., .96, .90, 1), Emission_Strength=.0))
    M.update(cloth=mat('Seat', (.050, .049, .050), .62, 0., Sheen_Weight=.25), lining=mat('Roof_Lining', (.34, .335, .32), .9), dash=mat('Dashboard', (.028, .028, .030), .55), pale=mat('Cabin_Pale', (.20, .195, .185), .7))
    return M


def match_camera(border=None, scale=.496, k='A'):
    """Put the camera where the photo was taken from. border: left, top, right, bottom in photo pixels."""
    c = CAM['C2' if k == 'C' else k]; R = rot(c[3:6]); W, Hh = SIZE[k]; sc = bpy.context.scene; cam = sc.camera or bpy.data.objects.new('Photo_Camera', bpy.data.cameras.new('Photo_Camera'))
    if not sc.camera: sc.collection.objects.link(cam); sc.camera = cam
    cam.data.sensor_width = 36; cam.data.lens = float(np.exp(c[6]) * 36); cam.data.clip_start = .05
    m = Matrix([[*map(float, r)] for r in np.stack([R[0], R[1], -R[2]], 1)]).to_4x4(); m.translation = Vector(map(float, c[:3])); cam.matrix_world = m
    r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = W, Hh, 100
    r.resolution_x, r.resolution_y = round(W * scale), round(Hh * scale)
    if border: r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = border[0] / W, border[2] / W, 1 - border[3] / Hh, 1 - border[1] / Hh
    return cam


def ramp_world(name, stops, noise=.16, strength=1., scale=5., patch=.28):
    """A sky drawn from height above the horizon, broken up a little like trees and cloud."""
    w = bpy.data.worlds.new(name); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; n = nt.nodes.new; bg = nt.nodes['Background']; tc, sp, rp, ns, mx, mp = n('ShaderNodeTexCoord'), n('ShaderNodeSeparateXYZ'), n('ShaderNodeValToRGB'), n('ShaderNodeTexNoise'), n('ShaderNodeMath'), n('ShaderNodeMapRange')
    ns.inputs['Scale'].default_value = scale; ns.inputs['Detail'].default_value = 8; ns.inputs['Roughness'].default_value = .62; mp.inputs['From Min'].default_value = .3; mp.inputs['From Max'].default_value = .7; mp.inputs['To Min'].default_value = -noise; mp.inputs['To Max'].default_value = noise
    nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(tc.outputs['Generated'], ns.inputs['Vector']); nt.links.new(ns.outputs[0], mp.inputs[0]); nt.links.new(sp.outputs['Z'], mx.inputs[0]); nt.links.new(mp.outputs[0], mx.inputs[1]); nt.links.new(mx.outputs[0], rp.inputs[0])
    e = rp.color_ramp.elements; e[0].position, e[0].color = stops[0][0], (*stops[0][1], 1); e[1].position, e[1].color = stops[-1][0], (*stops[-1][1], 1)
    for p, c in stops[1:-1]: k = e.new(p); k.color = (*c, 1)
    n2, r2, ml = n('ShaderNodeTexNoise'), n('ShaderNodeValToRGB'), n('ShaderNodeMix'); n2.inputs['Scale'].default_value = 1.9; n2.inputs['Detail'].default_value = 6; r2.color_ramp.elements[0].position = .40; r2.color_ramp.elements[0].color = (patch, patch, patch, 1); r2.color_ramp.elements[1].position = .56; ml.data_type = 'RGBA'; ml.blend_type = 'MULTIPLY'; ml.inputs['Factor'].default_value = 1.
    nt.links.new(tc.outputs['Generated'], n2.inputs['Vector']); nt.links.new(n2.outputs[0], r2.inputs[0]); nt.links.new(rp.outputs[0], ml.inputs['A']); nt.links.new(r2.outputs[0], ml.inputs['B']); nt.links.new(ml.outputs['Result'], bg.inputs[0]); bg.inputs[1].default_value = strength


def paving(gain=1.):
    m = bpy.data.materials.new('Paving'); m.use_nodes = True; nt = m.node_tree; n = nt.nodes.new; b = nt.nodes['Principled BSDF']; tc, mp, br, ns, mx, bp, n2 = n('ShaderNodeTexCoord'), n('ShaderNodeMapping'), n('ShaderNodeTexBrick'), n('ShaderNodeTexNoise'), n('ShaderNodeMix'), n('ShaderNodeBump'), n('ShaderNodeTexNoise')
    mp.inputs['Rotation'].default_value = (0, 0, math.radians(38)); br.inputs['Color1'].default_value = (.50, .375, .315, 1); br.inputs['Color2'].default_value = (.37, .285, .245, 1); br.inputs['Mortar'].default_value = (.11, .092, .082, 1); br.inputs['Scale'].default_value = 1.; br.inputs['Brick Width'].default_value = .22; br.inputs['Row Height'].default_value = .11; br.inputs['Mortar Size'].default_value = .005; br.inputs['Mortar Smooth'].default_value = .4
    ns.inputs['Scale'].default_value = 3; ns.inputs['Detail'].default_value = 8; n2.inputs['Scale'].default_value = 90; n2.inputs['Detail'].default_value = 5; mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = .75
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], br.inputs['Vector']); nt.links.new(tc.outputs['Object'], ns.inputs['Vector']); nt.links.new(tc.outputs['Object'], n2.inputs['Vector']); rp = n('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[0].color = (.45, .45, .45, 1); rp.color_ramp.elements[1].position = .7; rp.color_ramp.elements[1].color = (1.15, 1.12, 1.1, 1); nt.links.new(ns.outputs[0], rp.inputs[0])
    nt.links.new(br.outputs['Color'], mx.inputs['A']); nt.links.new(rp.outputs[0], mx.inputs['B']); gm, dt, mr = n('ShaderNodeMix'), n('ShaderNodeVectorMath'), n('ShaderNodeMapRange'); gm.data_type = 'RGBA'; gm.blend_type = 'MULTIPLY'; gm.inputs['Factor'].default_value = 1.; dt.operation = 'DOT_PRODUCT'; dt.inputs[1].default_value = (.62, .78, 0); mr.inputs['From Min'].default_value = -.6; mr.inputs['From Max'].default_value = 1.1; mr.inputs['To Min'].default_value = .30 * gain; mr.inputs['To Max'].default_value = 1.45 * gain
    nt.links.new(tc.outputs['Object'], dt.inputs[0]); nt.links.new(dt.outputs['Value'], mr.inputs[0]); nt.links.new(mx.outputs['Result'], gm.inputs['A']); nt.links.new(mr.outputs[0], gm.inputs['B']); nt.links.new(gm.outputs['Result'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .82
    ad = n('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = -1.; nt.links.new(br.outputs['Fac'], ad.inputs[0]); sc = n('ShaderNodeMath'); sc.operation = 'MULTIPLY'; sc.inputs[1].default_value = .5; nt.links.new(n2.outputs[0], sc.inputs[0]); nt.links.new(sc.outputs[0], ad.inputs[2]); bp.inputs['Distance'].default_value = .004; nt.links.new(ad.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal']); return m


def ground(m, size=30.):
    me = bpy.data.meshes.new('Ground'); s = size; me.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new('Ground', me); bpy.context.scene.collection.objects.link(o); return o


SKIES = dict(front=[(0., (.30, .27, .25)), (.07, (.10, .115, .095)), (.16, (.10, .13, .10)), (.27, (.58, .67, .78)), (.40, (1.45, 1.66, 2.0)), (.72, (1.95, 2.22, 2.70)), (1., (2.1, 2.40, 2.90))],
             rear=[(0., (.34, .30, .27)), (.07, (.13, .13, .11)), (.30, (.13, .15, .13)), (.44, (.42, .46, .50)), (.58, (2.05, 2.25, 2.62)), (.80, (3.4, 3.75, 4.35)), (1., (3.8, 4.15, 4.8))])


def daylight(strength=1., sky='front'):
    """Open shade, like the photo: bright cloud overhead, dark planting all round, brick paving below."""
    ramp_world('Shade', SKIES[sky], .13, strength, patch=.62); ground(paving(1.8 if sky == 'rear' else 1.))
    m = bpy.data.materials.new('Hedge'); m.use_nodes = True; nt = m.node_tree; n = nt.nodes.new; b = nt.nodes['Principled BSDF']; tc, v, rp = n('ShaderNodeTexCoord'), n('ShaderNodeTexNoise'), n('ShaderNodeValToRGB'); v.inputs['Scale'].default_value = 7; v.inputs['Detail'].default_value = 9; v.inputs['Roughness'].default_value = .7
    e = rp.color_ramp.elements; e[0].position, e[0].color = .42, (.004, .006, .004, 1); e[1].position, e[1].color = .72, (.10, .17, .05, 1); nt.links.new(tc.outputs['Object'], v.inputs['Vector']); nt.links.new(v.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .6
    me = bpy.data.meshes.new('Hedge'); me.from_pydata([(-9, 2.2, 0), (3.2, 3.4, 0), (3.2, 3.4, 3.2), (-9, 2.2, 3.2)], [], [(0, 1, 2, 3)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new('Hedge', me))
    c = bpy.context.scene.camera
    if c: c.data.dof.use_dof = True; c.data.dof.focus_distance = 5.2; c.data.dof.aperture_fstop = 2.2


def studio(car=(.4, -.35, .55)):
    """Dark studio with long soft lights, to see the shape by its reflections."""
    w = bpy.data.worlds.new('Dark'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.012, .013, .015, 1)
    ground(mat('Studio_Floor', (.035, .036, .038), .28))
    for name, at, size, power, col in (('Top', (.3, 0, 3.6), (5.5, 1.5), 330, (1, 1, 1)), ('Side', (1.0, -5.0, 1.9), (6.5, .55), 230, (1, .985, .96)), ('Front', (6.0, .8, 2.0), (.5, 4.2), 190, (.95, .975, 1)), ('Edge', (-1.5, -3.6, 3.2), (3.2, .35), 120, (.92, .96, 1)), ('Low', (4.4, -3.4, .5), (2.2, .22), 26, (1, 1, 1))):
        l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = power; l.color = col; o = bpy.data.objects.new(name, l); o.location = at; bpy.context.scene.collection.objects.link(o); o.rotation_euler = (Vector(car) - Vector(at)).to_track_quat('-Z', 'Y').to_euler()


def look(loc, tgt, lens, w, h, fstop=5.6):
    sc = bpy.context.scene; cam = sc.camera or bpy.data.objects.new('View', bpy.data.cameras.new('View'))
    if not sc.camera: sc.collection.objects.link(cam); sc.camera = cam
    cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens; cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (Vector(tgt) - Vector(loc)).length; cam.data.dof.aperture_fstop = fstop; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100


def recolour(rgb, metal=.0, rough=.45):
    b = bpy.data.materials['Paint'].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough


def engine(samples=64):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.refresh_devices()
    for d in p.devices: d.use = d.type == 'METAL'
    sc.cycles.device = 'CPU' if __import__('os').environ.get('CPU') else 'GPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.adaptive_threshold = .02; sc.cycles.max_bounces = 10; sc.cycles.transparent_max_bounces = 12; sc.cycles.sample_clamp_indirect = 5
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = os.environ.get('LOOK', 'AgX - Medium High Contrast'); sc.render.image_settings.file_format = 'PNG'
    sc.view_settings.exposure += float(os.environ.get('EXPO', '0'))
    for k in dir(sc.render):
        if k.startswith('use_stamp_'): setattr(sc.render, k, False)
