"""What makes the car look like metal, rubber and glass instead of plastic: paint with flakes under a clear coat, tyres with worn, ribbed sidewalls, deep red lamps, brushed discs."""
import bpy, math
HUB = (-2.651, .308)                                                                       # every wheel in the film is the straight-ahead rear one, reused


class Net:
    """Short way to wire shader nodes."""
    def __init__(self, nt): self.nt = nt
    def node(self, kind, **k):
        n = self.nt.nodes.new('ShaderNode' + kind)
        for a, v in k.items(): setattr(n, a, v)
        return n
    def put(self, sock, v):
        if v is None: return
        if hasattr(v, 'node'): self.nt.links.new(v, sock)
        else: sock.default_value = v
    def math(self, op, a, b=None, c=None, clamp=False):
        n = self.node('Math', operation=op, use_clamp=clamp); [self.put(n.inputs[i], v) for i, v in enumerate((a, b, c))]; return n.outputs[0]
    def vec(self, op, a, b=None, k=None):
        n = self.node('VectorMath', operation=op); self.put(n.inputs[0], a); self.put(n.inputs[1], b)
        if k is not None: self.put(n.inputs['Scale'], k)
        return n.outputs['Value' if op in ('DOT_PRODUCT', 'LENGTH', 'DISTANCE') else 'Vector']
    def range(self, v, a, b, c, d, smooth=True):
        n = self.node('MapRange', interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR'); [self.put(n.inputs[i], q) for i, q in enumerate((v, a, b, c, d))]; return n.outputs[0]
    def mix(self, f, a, b, kind='MIX'):
        n = self.node('Mix', data_type='RGBA', blend_type=kind); self.put(n.inputs[0], f); self.put(n.inputs['A'], a); self.put(n.inputs['B'], b); return n.outputs['Result']


def fresh(name):
    m = bpy.data.materials[name]; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    for n in [n for n in nt.nodes if n.type not in ('BSDF_PRINCIPLED', 'OUTPUT_MATERIAL')]: nt.nodes.remove(n)
    return Net(nt), b


def paint(read=None):
    """read(net, name) gives the paint colour ('paint') and how metallic it is ('metal') of this car."""
    N, b = fresh('Paint'); col, met = read(N, 'paint'), read(N, 'metal'); geo = N.node('NewGeometry'); pos = N.node('TexCoord').outputs['Object']; far = N.node('CameraData').outputs['View Distance']
    # flakes: tiny mirrors about 0.35 mm apart, each tilted a little its own way. Two sizes, and they melt into the paint further away than an arm's length or two
    near = N.range(far, 1.2, 4.5, 1., .0); V = []
    for sc, amt in ((2600., .20), (1100., .13)):
        v = N.node('TexVoronoi', feature='F1', voronoi_dimensions='3D'); N.put(v.inputs['Vector'], pos); v.inputs['Scale'].default_value = sc; V.append(N.vec('SCALE', N.vec('SUBTRACT', v.outputs['Color'], (.5, .5, .5)), k=N.math('MULTIPLY', near, amt)))
    nrm = N.vec('NORMALIZE', N.vec('ADD', geo.outputs['Normal'], N.vec('SCALE', N.vec('ADD', V[0], V[1]), k=met))); N.put(b.inputs['Normal'], nrm)
    face = N.vec('DOT_PRODUCT', geo.outputs['Normal'], geo.outputs['Incoming']); face = N.math('ABSOLUTE', face); flop = N.range(face, .12, .92, 0., 1.)
    deep = N.mix(1., col, (.36, .38, .44, 1), 'MULTIPLY'); lit = N.mix(1., col, (1.22, 1.20, 1.17, 1), 'MULTIPLY'); metal = N.mix(flop, deep, lit); N.put(b.inputs['Base Color'], N.mix(met, col, metal))
    N.put(b.inputs['Metallic'], met); rough = N.math('ADD', .30, N.math('MULTIPLY', N.math('SUBTRACT', 1., near), .07)); N.put(b.inputs['Roughness'], N.math('ADD', rough, N.math('MULTIPLY', N.math('SUBTRACT', 1., met), .20)))
    # clear coat: glassy, with the very faint orange peel every factory finish has
    pe = N.node('TexNoise'); N.put(pe.inputs['Vector'], pos); pe.inputs['Scale'].default_value = 210; pe.inputs['Detail'].default_value = 1.5; bp = N.node('Bump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .0000045; N.put(bp.inputs['Height'], pe.outputs[0]); N.put(b.inputs['Coat Normal'], bp.outputs[0])
    b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat Roughness'].default_value = .012; b.inputs['Coat IOR'].default_value = 1.52; b.inputs['Specular IOR Level'].default_value = .3


def polar(N):
    s = N.node('SeparateXYZ'); N.put(s.inputs[0], N.node('TexCoord').outputs['Object']); x, z = N.math('SUBTRACT', s.outputs[0], HUB[0]), N.math('SUBTRACT', s.outputs[2], HUB[1]); return N.math('SQRT', N.math('ADD', N.math('MULTIPLY', x, x), N.math('MULTIPLY', z, z))), N.math('ARCTAN2', z, x), s.outputs[1]


def tyre():
    """Dark grey rubber, dustier on the tread, with the fine moulded ribs and rings of a real sidewall."""
    N, b = fresh('Tyre'); r, a, y = polar(N); pos = N.node('TexCoord').outputs['Object']; side = N.math('MULTIPLY', N.range(r, .214, .222, 0., 1.), N.range(r, .296, .302, 1., 0.)); band = N.math('MULTIPLY', N.range(r, .2755, .2765, 0., 1.), N.range(r, .2895, .2905, 1., 0.)); low = N.math('MULTIPLY', N.range(r, .2255, .2262, 0., 1.), N.range(r, .2335, .2342, 1., 0.))
    ribs = N.math('MULTIPLY', N.range(N.math('SINE', N.math('MULTIPLY', a, 420.)), -.2, .5, 0., 1.), N.math('ADD', band, N.math('MULTIPLY', low, .6))); rings = sum_(N, [N.range(N.math('ABSOLUTE', N.math('SUBTRACT', r, q)), .0004, .0011, 1., 0.) for q in (.2243, .2352, .2738, .2925)]); h = N.math('ADD', N.math('MULTIPLY', ribs, .55), rings)
    f = N.node('TexNoise'); N.put(f.inputs['Vector'], pos); f.inputs['Scale'].default_value = 1100; f.inputs['Detail'].default_value = 2; h = N.math('ADD', h, N.math('MULTIPLY', f.outputs[0], .22)); bp = N.node('Bump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .0011; N.put(bp.inputs['Height'], h); N.put(b.inputs['Normal'], bp.outputs[0])
    d = N.node('TexNoise'); N.put(d.inputs['Vector'], pos); d.inputs['Scale'].default_value = 9; d.inputs['Detail'].default_value = 7; dust = N.range(d.outputs[0], .35, .75, .0, 1.); c = N.mix(dust, (.0135, .0135, .0145, 1), (.022, .0215, .021, 1)); c = N.mix(N.math('MULTIPLY', N.range(r, .300, .309, 0., 1.), .7), c, (.036, .034, .032, 1)); c = N.mix(N.math('MULTIPLY', rings, .55), c, (.005, .005, .005, 1)); c = N.mix(N.math('MULTIPLY', band, .35), c, (.034, .034, .035, 1)); N.put(b.inputs['Base Color'], c)
    N.put(b.inputs['Roughness'], N.math('ADD', .44, N.math('MULTIPLY', dust, .16))); b.inputs['Specular IOR Level'].default_value = .42


def sum_(N, L):
    o = L[0]
    for q in L[1:]: o = N.math('ADD', o, q)
    return o


def disc():
    """Turned steel: fine rings that stretch the light, a trace of rust at the edge."""
    N, b = fresh('Disc'); r, a, y = polar(N); n = N.node('TexNoise', noise_dimensions='1D'); N.put(n.inputs['W'], N.math('MULTIPLY', r, 5200.)); n.inputs['Scale'].default_value = 1.; bp = N.node('Bump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .00012; N.put(bp.inputs['Height'], n.outputs[0]); N.put(b.inputs['Normal'], bp.outputs[0])
    e = N.range(N.math('ABSOLUTE', N.math('SUBTRACT', r, .106)), .026, .031, 0., 1.); N.put(b.inputs['Base Color'], N.mix(e, (.40, .39, .38, 1), (.11, .072, .050, 1))); N.put(b.inputs['Roughness'], N.math('ADD', .26, N.math('MULTIPLY', e, .4)))


def lamp_red(read):
    """Deep red plastic over its own light: hottest along the middle, darker to the edges, never washed out to pink."""
    N, b = fresh('Tail_Red'); on = read(N, 'tail'); pos = N.node('TexCoord').outputs['Object']; s = N.node('SeparateXYZ'); N.put(s.inputs[0], pos); geo = N.node('NewGeometry'); face = N.math('ABSOLUTE', N.vec('DOT_PRODUCT', geo.outputs['Normal'], geo.outputs['Incoming']))
    rib = N.math('SINE', N.math('MULTIPLY', s.outputs[1], 2 * math.pi / .0032)); glow = N.math('MULTIPLY', N.range(face, .1, .95, .45, 1.), N.math('ADD', .84, N.math('MULTIPLY', rib, .16)))
    b.inputs['Base Color'].default_value = (.12, .002, .003, 1); b.inputs['Roughness'].default_value = .16; b.inputs['Coat Weight'].default_value = .8; b.inputs['Coat Roughness'].default_value = .02; b.inputs['Emission Color'].default_value = (1., .0045, .0030, 1); N.put(b.inputs['Emission Strength'], N.math('MULTIPLY', N.math('MULTIPLY', on, glow), 2.1))
    bp = N.node('Bump'); bp.inputs['Strength'].default_value = .6; bp.inputs['Distance'].default_value = .0004; N.put(bp.inputs['Height'], rib); N.put(b.inputs['Normal'], bp.outputs[0])
    N, b = fresh('Bright_Bar'); on = read(N, 'tail'); s = N.node('SeparateXYZ'); N.put(s.inputs[0], N.node('TexCoord').outputs['Object']); rib = N.math('SINE', N.math('MULTIPLY', s.outputs[1], 2 * math.pi / .0060)); b.inputs['Base Color'].default_value = (.55, .06, .05, 1); b.inputs['Metallic'].default_value = .5; b.inputs['Roughness'].default_value = .14; b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat Roughness'].default_value = .01
    b.inputs['Emission Color'].default_value = (1., .012, .007, 1); N.put(b.inputs['Emission Strength'], N.math('MULTIPLY', N.math('MULTIPLY', on, N.math('ADD', .85, N.math('MULTIPLY', rib, .15))), 5.2))


def lamp_white(read):
    """Day light bar as frosted plastic lit from inside, projectors as real lenses with a hot middle."""
    N, b = fresh('Light_Guide'); on = read(N, 'lamps'); geo = N.node('NewGeometry'); face = N.math('ABSOLUTE', N.vec('DOT_PRODUCT', geo.outputs['Normal'], geo.outputs['Incoming'])); b.inputs['Base Color'].default_value = (.62, .64, .66, 1); b.inputs['Roughness'].default_value = .22; b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat Roughness'].default_value = .02; b.inputs['Emission Color'].default_value = (.86, .93, 1., 1); N.put(b.inputs['Emission Strength'], N.math('ADD', .02, N.math('MULTIPLY', on, N.range(face, .05, .9, 3.6, 9.5))))
    N, b = fresh('Projector_Lens'); on = read(N, 'lamps'); geo = N.node('NewGeometry'); refl = N.node('LayerWeight'); refl.inputs[0].default_value = .5; face = N.math('ABSOLUTE', N.vec('DOT_PRODUCT', geo.outputs['Normal'], geo.outputs['Incoming'])); hot = N.math('POWER', face, 9.); b.inputs['Base Color'].default_value = (.055, .060, .070, 1); b.inputs['Roughness'].default_value = .03; b.inputs['Transmission Weight'].default_value = 0.; b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat Roughness'].default_value = 0.
    b.inputs['Emission Color'].default_value = (.90, .95, 1., 1); N.put(b.inputs['Emission Strength'], N.math('ADD', .01, N.math('MULTIPLY', on, N.math('ADD', .10, N.math('MULTIPLY', N.math('ADD', N.math('MULTIPLY', N.math('POWER', face, 40.), 6.), hot), .85)))))


def cast(m, world=False):
    """Cloudy, slightly pitted concrete under the colour."""
    N = Net(m.node_tree); b = m.node_tree.nodes['Principled BSDF']; pos = N.node('NewGeometry').outputs['Position'] if world else N.node('TexCoord').outputs['Object']; L = b.inputs['Base Color'].links; col = L[0].from_socket if L else tuple(b.inputs['Base Color'].default_value)
    def noise(sc, det, st=(1, 1, 1)): mp = N.node('Mapping'); mp.inputs['Scale'].default_value = st; N.put(mp.inputs[0], pos); t = N.node('TexNoise'); N.put(t.inputs['Vector'], mp.outputs[0]); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = det; t.inputs['Roughness'].default_value = .62; return t.outputs[0]
    cl, st, pit = noise(.9, 8), noise(1.6, 6, (1, 1, .12)), noise(60, 4); v = N.math('MULTIPLY', N.range(cl, .3, .7, .55, 1.25), N.range(st, .3, .7, .78, 1.12)); q = N.node('CombineColor'); [N.put(q.inputs[k], v) for k in range(3)]; N.put(b.inputs['Base Color'], N.mix(1., col, q.outputs[0], 'MULTIPLY'))
    bp = N.node('Bump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .004; N.put(bp.inputs['Height'], N.math('ADD', pit, N.math('MULTIPLY', cl, 2.))); N.put(b.inputs['Normal'], bp.outputs[0]); return m


def small(tex=None):
    """Quiet fixes for the parts that looked moulded in one go."""
    P = lambda n: bpy.data.materials[n].node_tree.nodes['Principled BSDF'].inputs if n in bpy.data.materials else None
    for n, k in dict(Satin_Black=dict(rgb=(.016, .016, .0175), Roughness=.50), Machined=dict(rgb=(.86, .855, .84), Roughness=.31), Wheel_Black=dict(Roughness=.22), Gloss_Black=dict(rgb=(.004, .004, .0045), Roughness=.20), Chrome=dict(rgb=(.70, .71, .72), Roughness=.05), Satin_Aluminium=dict(rgb=(.52, .53, .54), Roughness=.20), Plate=dict(Roughness=.38)).items():
        q = P(n)
        if q is None: continue
        for a, v in k.items():
            if a == 'rgb': q['Base Color'].default_value = (*v, 1)
            else: q[a].default_value = v


def dress(read): paint(read); tyre(); disc(); lamp_red(read); lamp_white(read); small()
