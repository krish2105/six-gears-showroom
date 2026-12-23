"""The soft shadow under the car, seen from above, for the live view. Runs on the processor so it does not disturb other renders."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'reel')]
from stage import *
clean(); M, car, piv = load_car(); r, o = put_car(car, 0); o.visible_camera = False; world((1, 1, 1)); obj('Floor', [(-3.2, -1.8, 0), (3.2, -1.8, 0), (3.2, 1.8, 0), (-3.2, 1.8, 0)], [(0, 1, 2, 3)], S.mat('F', (.8, .8, .8), 1.))
c = bpy.data.objects.new('C', bpy.data.cameras.new('C')); bpy.context.scene.collection.objects.link(c); c.data.type = 'ORTHO'; c.data.ortho_scale = 6.4; c.location = (0, 0, 9); sc = bpy.context.scene; sc.camera = c; engine(48, 1024, 576, 0, 'None', 0.); sc.view_settings.view_transform = 'Standard'; sc.cycles.device = 'CPU'; sc.render.filepath = os.path.join(H, 'build', 'shadow.png'); bpy.ops.render.render(write_still=True); print('SHADOW done')
