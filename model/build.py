"""One part:  blender -b -P build.py -- part NAME            saves renders/cache/NAME.blend
Picture:   blender -b -P build.py -- show OUT.png SAMPLES [view]   joins the saved parts and renders them"""
import sys, os, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
t0 = time.time(); a = sys.argv[sys.argv.index('--') + 1:]; CACHE = os.path.join(HERE, '..', 'renders', 'cache'); os.makedirs(CACHE, exist_ok=True); PARTS = [p for p in {'all': 'body lamp nose wheel inner side back tail detail dash seats console doors bay'}.get(os.environ.get('PARTS'), os.environ.get('PARTS', 'body lamp nose wheel inner side back tail detail cabin')).split() if os.path.exists(os.path.join(CACHE, p + '.blend'))]
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
import scene, importlib
M = scene.materials()
if a[0] == 'part':
    importlib.import_module(a[1]).build(M); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(CACHE, a[1] + '.blend')); print(f'BUILT {a[1]} {time.time() - t0:.1f}s', flush=True)
else:
    for p in PARTS:
        with bpy.data.libraries.load(os.path.join(CACHE, p + '.blend')) as (src, dst): dst.objects = src.objects
        for o in dst.objects:
            bpy.context.scene.collection.objects.link(o)
            for s in o.material_slots: s.material = bpy.data.materials[s.material.name.split('.')[0]]
    if 'face' in PARTS:                                              # the December 2026 car: its own pieces instead of the earlier ones
        sys.path.insert(0, os.path.join(HERE, '..', 'site3d')); import parts
        for o in list(bpy.data.objects):
            if parts.OLD.match(o.name.split('.')[0]): bpy.data.objects.remove(o)
    import views; views.set_up(a[3] if len(a) > 3 else 'photo'); os.environ.get('OPEN') and views.opened(os.environ['OPEN']); scene.engine(int(a[2])); bpy.context.scene.render.filepath = os.path.abspath(a[1])
    if len(a) > 4: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[4]), compress=True)
    bpy.ops.render.render(write_still=True); vs = bpy.context.scene.view_settings; e0 = vs.exposure
    for i, q in enumerate(filter(None, os.environ.get('VARIANTS', '').split(';'))):              # the same render, developed differently: exposure:look
        e, l = q.split(':'); vs.exposure = float(e); vs.look = 'AgX - ' + l if l not in ('None', '') else 'None'; bpy.data.images['Render Result'].save_render(os.path.abspath(a[1])[:-4] + f'_{i}.png')
    print(f'DONE {time.time() - t0:.1f}s', sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'), 'faces')
