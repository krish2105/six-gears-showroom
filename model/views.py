"""Lighting and camera for each picture."""
import bpy, scene


def set_up(v):
    if v.startswith('soft'):                                                # soft:from x,y,z;to x,y,z;lens   parts on their own under plain studio light
        a, b, l = v[5:].split(';'); w = bpy.data.worlds.new('Plain'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.34, .35, .37, 1); scene.look([float(q) for q in a.split(',')], [float(q) for q in b.split(',')], float(l), 1280, 800, 11.)
        for at, size, power in (((-.2, -2.6, 2.6), (2., 1.2), 60), ((-3.2, 1.6, 2.8), (1.6, 1.6), 45), ((1.2, 1.2, 2.2), (1.2, 1.2), 25)):
            l_ = bpy.data.lights.new('Soft', 'AREA'); l_.shape = 'RECTANGLE'; l_.size, l_.size_y = size; l_.energy = power; o = bpy.data.objects.new('Soft', l_); o.location = at; bpy.context.scene.collection.objects.link(o); o.rotation_euler = (scene.Vector((-1.4, 0, .7)) - scene.Vector(at)).to_track_quat('-Z', 'Y').to_euler()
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


def opened(spec):
    """Swing doors, bonnet and boot for a picture: 'Bonnet=1,DoorFR=.8'."""
    import sys, os, math, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site3d')); import parts; from mathutils import Matrix, Vector; K = {k: float(v) for k, v in (q.split('=') for q in spec.split(','))}
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        me = o.data; n = len(me.polygons)
        if o.name in parts.SPLIT:
            import bmesh; b = bmesh.new(); b.from_mesh(me); [bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=c, plane_no=v) for c, v in parts.CUTS]; b.to_mesh(me); b.free(); n = len(me.polygons)
        if not n: continue
        C = np.empty(n * 3); me.polygons.foreach_get('center', C); W = np.array(o.matrix_world); C = C.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]; g = parts.group(o.name, C)
        if (g == 'Simple').all(): o.hide_render = True
        for k in set(g) & set(K):
            q = o
            if (g != k).any():
                q = o.copy(); q.data = me.copy(); bpy.context.scene.collection.objects.link(q); trim(q.data, g != k)
            p = parts.PIVOTS[k]; a = math.radians(p['open'] * K[k]); q.matrix_world = Matrix.Translation(p['at']) @ Matrix.Rotation(a, 4, Vector(p['axis'])) @ Matrix.Translation(-Vector(p['at'])) @ q.matrix_world

        rest = np.isin(g, list(K))
        if rest.any() and not rest.all(): o.data = me.copy(); trim(o.data, rest)
        elif rest.any() and len(set(g)) > 1: o.hide_render = True


def trim(me, bad):
    import bmesh, numpy as np; b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[i] for i in np.nonzero(bad)[0]], context='FACES'); b.to_mesh(me); b.free()
