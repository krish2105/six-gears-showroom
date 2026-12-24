"""The picture sheet for the five Jaipur roads: pink plaster, sandstone, marble, painted arches, lattice windows, bazaar shops, signs. Shop names are invented."""
import os, sys, math; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from sheet import *; from brush import *
shape(4096, 2048)
# ---- surfaces
place('pink', tone('red_plaster_weathered', 512, (198, 135, 117), 1.0, .15), 4.); place('sand', tone('red_sandstone_wall', 512, (188, 110, 82), .9, .4), 3.); place('cream', tone('sandstone_blocks_05', 512, (222, 190, 146), .8, .5), 3.); place('marble', tone('marble_01', 512, (236, 232, 224), .35, .2), 4.); place('pave', tone('interlocking_concrete_pavers', 512, (188, 128, 104), 1.4, .3), 2.4)
g = np.asarray(photo('leafy_grass', 512)).astype(float); m = g.mean(-1, keepdims=True); g = m * np.array([.70, .98, .36]) * .8 + g * .22; place('grass', Image.fromarray((g * .92).clip(0, 255).astype(np.uint8)), 4.); place('earth', tone('dry_ground_rocks', 512, (178, 142, 102), 1.0, .5), 5.); place('rock', tone('rock_face_03', 512, (158, 122, 96), 1.15, .5), 7.)
# ---- bazaar shops, seen from the street
row(512); SILK = [(196, 30, 58), (232, 120, 20), (238, 186, 40), (28, 120, 84), (24, 78, 150), (126, 32, 110), (220, 70, 120), (240, 232, 214), (12, 140, 150), (150, 22, 30)]
def shop(k):
    im = new(512, 384, (150, 96, 70)); d = ImageDraw.Draw(im); W, H_ = 1024, 768; c = lambda: SILK[int(r.integers(0, len(SILK)))]; d.rectangle([0, 0, W, 70], fill=(238, 224, 196)); [d.rectangle([x, 26, x + 150, 40], fill=(255, 252, 240)) for x in (120, 430, 740)]
    if k == 0: # cloth in rolls and piles, scarves above
        for y in (110, 290, 470):
            x = 14
            while x < W - 30: w = int(r.integers(22, 44)); q = c(); d.rounded_rectangle([x, y, x + w, y + 160], 8, fill=q); d.line([x + w * .3, y + 6, x + w * .3, y + 154], fill=lerp(q, (255, 255, 255), .35), width=5); r.random() < .5 and [d.line([x + 4, y + j, x + w - 4, y + j], fill=(236, 196, 90), width=3) for j in (20, 28, 132, 140)]; x += w + 5
            d.rectangle([0, y + 160, W, y + 174], fill=(96, 58, 38))
        [d.polygon([(x, 66), (x + 66, 66), (x + 58, 66 + q), (x + 8, 66 + q)], fill=c()) for x, q in zip(range(30, W - 60, 120), r.integers(180, 330, 9))]
    elif k in (1, 2): # bangles, jewellery
        d.rectangle([0, 80, W, H_], fill=(70, 16, 30) if k == 2 else (236, 226, 206))
        for y in range(108, 640, 66):
            d.rectangle([0, y + 50, W, y + 58], fill=(210, 176, 110) if k == 2 else (150, 110, 80))
            for x in range(12, W - 20, 34 if k == 1 else 52): q = c() if k == 1 else (244, 196, 72); [d.ellipse([x + j * 4, y + 2, x + 22 + j * 4, y + 48], outline=q, width=5) for j in range(3)] if k == 1 else (d.arc([x, y, x + 42, y + 46], 10, 170, fill=q, width=6), [d.ellipse([x + 4 + j * 9, y + 26 + 10 * math.sin(j * .8), x + 12 + j * 9, y + 36 + 10 * math.sin(j * .8)], fill=(255, 226, 140)) for j in range(4)])
    elif k == 3: # curled slippers
        d.rectangle([0, 80, W, H_], fill=(222, 196, 160))
        for y in range(100, 660, 78):
            for x in range(16, W - 60, 70): q = c(); d.ellipse([x, y + 22, x + 56, y + 56], fill=q); d.polygon([(x + 44, y + 30), (x + 64, y + 8), (x + 56, y + 40)], fill=q); d.ellipse([x + 6, y + 26, x + 30, y + 44], fill=(60, 34, 24)); d.line([x + 34, y + 30, x + 46, y + 48], fill=(244, 206, 96), width=4)
            d.rectangle([0, y + 60, W, y + 68], fill=(120, 78, 50))
    elif k == 4: # block-printed quilts
        for i, x in enumerate(range(10, W - 60, 204)):
            q, p = c(), c(); d.rectangle([x, 88, x + 190, 650], fill=(242, 232, 212)); d.rectangle([x + 10, 100, x + 180, 640], outline=q, width=12); [flower(d, x + 38 + 38 * a, 140 + 44 * b, 11, q if (a + b) % 2 else p) for a in range(4) for b in range(11)]
    elif k == 5: # sweets and snacks
        d.rectangle([0, 80, W, H_], fill=(244, 236, 220)); [d.rectangle([x, 96, x + 230, 330], outline=(180, 140, 90), width=8) for x in (20, 270, 520, 770)]
        for y in (120, 200, 280): [d.ellipse([x, y, x + 26, y + 30], fill=c_) for x in range(40, W - 60, 34) for c_ in [[(240, 160, 40), (250, 214, 120), (196, 90, 30), (236, 236, 224)][int(x / 250) % 4]]]
        d.rectangle([0, 400, W, 640], fill=(200, 216, 220)); [(d.rectangle([x, 430, x + 108, 520], fill=(206, 206, 200)), [d.ellipse([x + 6 + 20 * a, 436 + 18 * b, x + 26 + 20 * a, 456 + 18 * b], fill=[(236, 150, 30), (226, 120, 24), (244, 226, 180), (150, 180, 70), (208, 80, 60)][i % 5]) for a in range(5) for b in range(4)]) for i, x in enumerate(range(16, W - 100, 124))]; d.rectangle([0, 560, W, 576], fill=(180, 40, 40))
    elif k == 6: # puppets and brass
        d.rectangle([0, 80, W, H_], fill=(176, 118, 82))
        for x in range(26, W - 40, 82): q = c(); y = 90 + int(r.integers(0, 40)); d.line([x + 24, 70, x + 24, y], fill=(40, 30, 20), width=2); d.polygon([(x + 24, y + 40), (x - 4, y + 180), (x + 54, y + 180)], fill=q); d.line([x + 2, y + 166, x + 48, y + 166], fill=(244, 206, 96), width=7); d.ellipse([x + 10, y, x + 40, y + 44], fill=(206, 146, 100)); d.pieslice([x + 4, y - 16, x + 46, y + 30], 180, 360, fill=c())
        for y in (420, 540): [(d.ellipse([x, y + 20, x + 60, y + 90], fill=(206, 156, 62)), d.rectangle([x + 20, y, x + 40, y + 26], fill=(186, 134, 46)), d.ellipse([x + 12, y + 32, x + 28, y + 56], fill=(250, 220, 140))) for x in range(20, W - 60, 86)]; d.rectangle([0, y + 90, W, y + 100], fill=(110, 66, 40))
    else: # wooden doors, closed
        d.rectangle([0, 0, W, H_], fill=(112, 66, 44)); [d.rectangle([x, 20, x + 118, H_ - 20], fill=(128, 78, 52), outline=(80, 44, 30), width=6) for x in range(6, W - 60, 128)]; [d.rectangle([x + 18, y, x + 100, y + 150], outline=(86, 48, 32), width=6) for x in range(6, W - 60, 128) for y in (50, 230, 410, 590)]; d.rectangle([W / 2 - 12, 340, W / 2 + 12, 420], fill=(190, 160, 90))
    if k < 7: # step and goods in front, shade towards the top corners
        d.rectangle([0, 652, W, H_], fill=(198, 150, 122)); [d.rounded_rectangle([x, 650 + int(r.integers(0, 20)), x + 90, 752], 10, fill=c()) for x in range(20, W - 80, 118) if r.random() < .6]
        a = np.asarray(im).astype(float); yy, xx = np.mgrid[0:H_, 0:W]; a[..., :3] *= (.62 + .38 * np.clip(1.25 - np.hypot((xx / W - .5) * 1.5, (yy / H_ - .35) * 1.2), 0, 1))[..., None]; im = Image.fromarray(a.astype(np.uint8))
    return fin(grain(im, .10, 4))
for k in range(8): place(f'shop{k}', shop(k))
# ---- more surfaces, windows and balconies
row(896); place('rubble', tone('rustic_stone_wall', 384, (176, 128, 94), 1.0, .5), 4.); place('scrub', tone('withered_grass', 384, (168, 142, 98), .9, .4), 5.); place('gravel', tone('sandy_gravel', 384, (186, 160, 130), 1.4, .4), 3.)
def win(w, h, jali, line=True, lit=0, dark=(58, 34, 30)): # an arched window in pink plaster with white painted lines
    im = new(w, h, PINK); d = ImageDraw.Draw(im); W, H_ = w * K, h * K; cx = W / 2; aw = W * .66; foot = H_ * .93; spring = H_ * .42; rise = aw * .52
    if line: border(d, [W * .05, H_ * .03, W * .95, H_ * .985], WHITE_, 5); border(d, [W * .09, H_ * .05, W * .91, H_ * .965], lerp(PINK, WHITE_, .55), 3)
    [d.line(arch(cx, foot, aw * q, spring, rise * q, 4), fill=WHITE_, width=t, joint='curve') for q, t in ((1.17, 7), (1.09, 3))]; inner = new(w, h, dark if not lit else (255, 190, 104), 255 if not lit else 90); q = ImageDraw.Draw(inner)
    if jali: q.rectangle([0, 0, W, H_], fill=(74, 40, 34)); lattice(q, (int(cx - aw / 2), int(spring - rise * 1.1), int(cx + aw / 2), int(foot)), 17, (206, 122, 98), 6, 0); [q.rectangle([cx - aw / 2, y, cx + aw / 2, y + 12], fill=(222, 142, 116)) for y in (spring, (spring + foot) / 2)]; q.rectangle([cx - 5, spring - rise, cx + 5, foot], fill=(222, 142, 116))
    else: # wooden shutters, half open
        leaf_ = (46, 98, 92) if r.random() < .5 else (120, 58, 40); [(q.rectangle([a, spring, b, foot], fill=leaf_), [q.rectangle([a + 6, y, b - 6, y + (foot - spring) / 3 - 14], outline=lerp(leaf_, (0, 0, 0), .4), width=5) for y in (spring + 7, spring + 7 + (foot - spring) / 3, spring + 7 + (foot - spring) / 1.5)]) for a, b in ((cx - aw / 2, cx - aw * .22), (cx + aw * .22, cx + aw / 2))]
    clip(im, arch(cx, foot, aw, spring, rise, 4), inner)
    for s in (-1, 1): flower(d, cx + s * aw * .47, spring - rise * .92, W * .035, WHITE_)
    d.rectangle([W * .13, foot, W * .87, foot + H_ * .02], fill=WHITE_); return fin(grain(im, .07, 3))
place('hawa', win(192, 384, True)); place('arch0', win(224, 384, False)); place('arch1', win(224, 384, False)); place('archj', win(224, 384, True))
def panel(w, h): # painted wall panel: a white frame, a vase with flowers
    im = new(w, h, PINK); d = ImageDraw.Draw(im); W, H_ = w * K, h * K; border(d, [W * .06, H_ * .03, W * .94, H_ * .97], WHITE_, 5); border(d, [W * .10, H_ * .05, W * .90, H_ * .95], WHITE_, 2); cx = W / 2; d.line(arch(cx, H_ * .90, W * .66, H_ * .34, W * .34, 5), fill=WHITE_, width=5, joint='curve'); d.polygon([(cx - W * .10, H_ * .86), (cx + W * .10, H_ * .86), (cx + W * .15, H_ * .74), (cx - W * .15, H_ * .74)], outline=WHITE_, width=5)
    for i in range(9): a = (i - 4) * .30; x, y = cx + math.sin(a) * W * .24, H_ * .72 - math.cos(a) * H_ * (.20 + .10 * (i % 2)); d.line([cx, H_ * .74, x, y], fill=WHITE_, width=3); flower(d, x, y, W * .035, WHITE_)
    return fin(grain(im, .07, 3))
place('panel', panel(192, 384))
def gate(w, h): # the big wooden city door
    im = new(w, h, (92, 56, 38)); d = ImageDraw.Draw(im); [d.rectangle([x, 0, x + 60, h * K], fill=lerp((104, 62, 42), (76, 44, 30), r.random())) for x in range(0, w * K, 64)]; [d.rectangle([0, y, w * K, y + 34], fill=(70, 42, 30)) for y in range(30, h * K, 130)]; [d.ellipse([x, y + 8, x + 18, y + 26], fill=(196, 160, 90)) for y in range(30, h * K, 130) for x in range(14, w * K, 44)]; return fin(grain(im, .15, 4))
place('gate', gate(256, 384)); 
place('glass', office(384, 384, (56, 88, 104), (214, 208, 198), 6, 3), 9.); place('glass2', office(384, 384, (70, 66, 60), (206, 140, 112), 5, 3), 9.)
def flats(w, h): # an ordinary Indian block of flats
    im = new(w, h, (232, 214, 188)); d = ImageDraw.Draw(im); W, H_ = w * K, h * K
    for j in range(3):
        y = j * H_ / 3
        for i in range(3): x = i * W / 3; d.rectangle([x + 40, y + 60, x + W / 3 - 40, y + H_ / 3 - 50], fill=(52, 62, 70)); d.line([x + W / 6, y + 60, x + W / 6, y + H_ / 3 - 50], fill=(236, 230, 220), width=8); d.rectangle([x + 26, y + 40, x + W / 3 - 26, y + 58], fill=(196, 160, 130)); r.random() < .4 and d.rectangle([x + W / 3 - 96, y + H_ / 3 - 92, x + W / 3 - 44, y + H_ / 3 - 54], fill=(214, 214, 210))
        d.rectangle([0, y + H_ / 3 - 18, W, y + H_ / 3], fill=(206, 176, 146))
    return fin(grain(im, .10, 4))
place('flats', flats(384, 384), 9.6); place('temple', win(224, 384, False, dark=(40, 34, 30)).convert('L').convert('RGB').point(lambda v: min(255, int(v * 1.35 + 30))))
# ---- shop boards: cream, black letters, all the same, as the old city asks for
row(1280); N = [('शंकर साड़ी भण्डार', 'Shankar Saree Bhandar', '112'), ('गुलाबी नगरी बंधेज', 'Pink Nagri Bandhej', '113'), ('राज ज्वैलर्स', 'Raj Jewels & Kundan', '114'), ('लाख चूड़ी घर', 'Lac Bangle House', '115'), ('मोजड़ी महल', 'Mojari Mahal', '116'), ('जयपुरी रजाई', 'Jaipuri Razai Store', '117'), ('मिष्ठान भण्डार', 'Shri Mishthan Bhandar', '118'), ('कठपुतली कला केंद्र', 'Kathputli Kala Kendra', '119'), ('नीली मिट्टी बर्तन', 'Blue Pottery House', '120'), ('मसाला बाज़ार', 'Rajasthani Masala', '121'), ('हवेली इत्र', 'Haveli Attar & Itra', '122'), ('सोना चाँदी वाला', 'Sona Chandi Wala', '123')]
for i, (a, b, n) in enumerate(N): im = new(680, 96, (244, 232, 204)); d = ImageDraw.Draw(im); d.rectangle([5, 5, 680 * K - 6, 96 * K - 6], outline=(150, 74, 52), width=8); d.text((36, 96), n, font=font(52), fill=(30, 22, 20), anchor='lm'); d.text((160, 98), a, font=font(88, True), fill=(26, 18, 16), anchor='lm'); w = d.textlength(a, font=font(88, True)); q = next(z for z in range(60, 20, -2) if d.textlength(b, font=font(z)) < 1140 - w); d.text((1320, 100), b, font=font(q), fill=(26, 18, 16), anchor='rm'); place(f'name{i}', fin(grain(im, .05, 4)))
# ---- strips: painted band, merlons, railings, bunting (see-through where alpha is 0)
row(1472); fr = new(1024, 96, PINK); d = ImageDraw.Draw(fr); [d.rectangle([0, y, 2048, y + 7], fill=WHITE_) for y in (6, 24, 160, 178)]
for i in range(16): x = 64 + i * 128; flower(d, x, 92, 34, WHITE_); d.polygon([(x + 64, 48), (x + 84, 92), (x + 64, 136), (x + 44, 92)], outline=WHITE_, width=6)
place('band', fin(grain(fr, .06, 3))); 
me = clear(1024, 96, PINK); d = ImageDraw.Draw(me)
for i in range(16): x = i * 128; d.polygon([(x + 6, 192), (x + 6, 96), (x + 16, 66), (x + 36, 48), (x + 52, 34), (x + 64, 4), (x + 76, 34), (x + 92, 48), (x + 112, 66), (x + 122, 96), (x + 122, 192)], fill=(*PINK, 255)); d.line([(x + 18, 170), (x + 18, 100), (x + 40, 62), (x + 64, 26), (x + 88, 62), (x + 110, 100), (x + 110, 170)], fill=(*WHITE_, 255), width=6); flower(d, x + 64, 112, 18, WHITE_)
d.rectangle([0, 150, 2048, 192], fill=(*PINK, 255)); d.rectangle([0, 156, 2048, 164], fill=(*WHITE_, 255)); place('merlon', fin(me))
rl = clear(512, 96, (30, 60, 44)); d = ImageDraw.Draw(rl); [d.rectangle([0, y, 1024, y + 12], fill=(30, 64, 46, 255)) for y in (16, 168)]
for i in range(16): x = i * 64 + 32; d.rectangle([x - 5, 16, x + 5, 180], fill=(30, 64, 46, 255)); d.polygon([(x - 12, 18), (x, 0), (x + 12, 18)], fill=(200, 160, 70, 255)); d.ellipse([x + 8, 76, x + 56, 124], outline=(30, 64, 46, 255), width=8)
place('rail', fin(rl)); jr = clear(512, 96, (206, 140, 110)); d = ImageDraw.Draw(jr); lattice(d, (0, 0, 1024, 192), 44, (206, 140, 110, 255), 15, 1); [d.rectangle(q, fill=(214, 150, 120, 255)) for q in ((0, 0, 1024, 22), (0, 166, 1024, 192), *((x, 0, x + 34, 192) for x in range(0, 1024, 256)))]; place('jali', fin(jr))
bu = clear(1024, 96, (200, 60, 40)); d = ImageDraw.Draw(bu); P = [(x, 14 + 40 * math.sin(math.pi * (x % 1024) / 1024)) for x in range(0, 2049, 16)]; d.line(P, fill=(60, 40, 30, 255), width=4); [d.polygon([(x, 14 + 40 * math.sin(math.pi * (x % 1024) / 1024)), (x + 50, 14 + 40 * math.sin(math.pi * ((x + 50) % 1024) / 1024)), (x + 25, 104 + 40 * math.sin(math.pi * ((x + 25) % 1024) / 1024))], fill=(*SILK[i % 5], 255)) for i, x in enumerate(range(8, 2000, 64))]; place('bunting', fin(bu))
# ---- greenery and cloth
row(1568)
place('hedge', leaves(768, 160, 15000, G, lambda x, y: 1 if y > top_(x) + .06 else .4 if y > top_(x) else 0)); place('blooms', leaves(768, 160, 15000, G, lambda x, y: 1 if y > top_(x) + .06 else .4 if y > top_(x) else 0, [(214, 40, 110), (240, 120, 30), (250, 206, 60), (232, 66, 60)], .42)); place('creeper', leaves(512, 160, 9000, G, lambda x, y: max(0, 1.05 - y * (1.1 + .7 * math.sin(x * 19) + .5 * math.sin(x * 47 + 1))), [(206, 30, 110), (228, 60, 140)], .55))
aw = new(256, 160, (236, 226, 204)); d = ImageDraw.Draw(aw); [d.rectangle([x, 0, x + 32, 320], fill=(176, 58, 40)) for x in range(0, 512, 64)]; place('awning', fin(grain(aw, .08, 4)), 1.6); kb = new(256, 160, (240, 186, 30)); d = ImageDraw.Draw(kb); d.rectangle([0, 0, 256, 320], fill=(26, 26, 28)); place('kerb', fin(grain(kb, .16, 5))); kw = new(256, 160, (236, 234, 226)); d = ImageDraw.Draw(kw); d.rectangle([0, 0, 256, 320], fill=(28, 28, 30)); place('kerbw', fin(grain(kw, .14, 5))); place('plain', Image.new('RGB', (64, 160), (236, 236, 236))); place('bulb', Image.new('RGBA', (64, 160), (255, 206, 130, 0)))
pc = clear(256, 160, (150, 150, 150)); d = ImageDraw.Draw(pc); [d.rectangle([0, y, 512, y + 16], fill=(222, 222, 216, 255)) for y in (30, 200)]; [d.rectangle([x, 0, x + 20, 320], fill=(222, 222, 216, 255)) for x in (0, 246, 490)]; [d.rectangle([x, 46, x + 7, 200], fill=(222, 222, 216, 255)) for x in range(36, 500, 26)]; place('fence', fin(pc))
# ---- signs
row(1728)
put('jln1', 512, 160, GREEN_, [('जवाहरलाल नेहरू मार्ग', True, 38, 30, 50, 'lm'), ('Jawaharlal Nehru Marg', False, 38, 30, 110, 'lm')], [(462, 80, 38, 0)]); put('jln2', 512, 160, GREEN_, [('हवाई अड्डा  Airport', True, 36, 30, 50, 'lm'), ('टोंक रोड  Tonk Road', True, 36, 30, 110, 'lm')], [(462, 80, 38, -1)]); put('jln3', 512, 160, GREEN_, [('अल्बर्ट हॉल  Albert Hall', True, 35, 30, 50, 'lm'), ('चारदीवारी  Walled City', True, 35, 30, 110, 'lm')], [(462, 80, 38, 0)])
put('bazaar', 512, 160, BLUE, [('जौहरी बाज़ार', True, 46, 256, 52, 'mm'), ('Johari Bazaar', False, 46, 256, 112, 'mm')]); put('amer', 512, 160, GREEN_, [('आमेर  Amer  6 km', True, 38, 30, 50, 'lm'), ('जल महल  Jal Mahal', True, 38, 30, 110, 'lm')], [(462, 80, 38, 0)]); put('fort', 512, 160, (116, 62, 34), [('नाहरगढ़ दुर्ग', True, 44, 30, 52, 'lm'), ('Nahargarh Fort  3 km', False, 42, 30, 112, 'lm')], [(462, 80, 38, 0)]); put('circle', 512, 160, BLUE, [('स्टैच्यू सर्कल', True, 46, 256, 52, 'mm'), ('Statue Circle', False, 46, 256, 112, 'mm')]); put('cscheme', 512, 160, GREEN_, [('सी-स्कीम  C-Scheme', True, 38, 30, 50, 'lm'), ('एम.आई. रोड  M.I. Road', True, 38, 30, 110, 'lm')], [(462, 80, 38, 1)])
row(1888); slow = new(160, 160, (244, 196, 30)); d = ImageDraw.Draw(slow); d.rectangle([8, 8, 311, 311], outline=(20, 20, 20), width=8); d.line([(100, 270), (100, 190), (220, 130), (220, 60)], fill=(20, 20, 20), width=26, joint='curve'); d.polygon([(190, 76), (250, 76), (220, 26)], fill=(20, 20, 20)); place('bend', fin(slow)); horn_ = new(320, 160, (244, 196, 30)); d = ImageDraw.Draw(horn_); d.rectangle([8, 8, 631, 311], outline=(20, 20, 20), width=8); d.text((320, 100), 'हॉर्न बजाएँ', font=font(96, True), fill=(20, 20, 20), anchor='mm'); d.text((320, 222), 'SOUND HORN', font=font(84), fill=(20, 20, 20), anchor='mm'); place('horn', fin(horn_))
place('ad0', ad((190, 40, 60), 'पधारो म्हारे देस', 'Welcome to Rajasthan')); place('ad1', ad((22, 74, 128), 'गुलाबी नगर', 'The Pink City, since 1727')); place('ad2', ad((236, 170, 40), 'चोखी चाय', 'Masala chai, all day', (90, 30, 16)))
mil = new(160, 160, (244, 240, 228)); d = ImageDraw.Draw(mil); d.rectangle([0, 0, 320, 110], fill=(240, 180, 30)); d.text((160, 58), 'आमेर', font=font(74, True), fill=(20, 20, 20), anchor='mm'); d.text((160, 210), '6', font=font(150), fill=(20, 20, 20), anchor='mm'); place('mile', fin(mil))
def lit(col, a, b, ink): im = new(384, 80, col, 120); d = ImageDraw.Draw(im); d.text((384, 82), a, font=font(74), fill=(*ink, 40), anchor='mm'); return fin(im)
place('lit0', lit((20, 60, 54), 'Rooftop Chai Cafe', '', (255, 232, 180))); place('lit1', lit((90, 20, 34), 'Dhani Rajasthani Thali', '', (255, 226, 170))); 
def cafe(k): # looking into a lit cafe at night: lamps on cords, shelves, a counter, guests at tables
    W, H_ = 640, 320; yy, xx = np.mgrid[0:H_, 0:W]; wall = np.array([(196, 128, 74), (176, 142, 104), (190, 104, 66)][k], float); a = wall * (1.05 - .55 * (yy / H_))[..., None] * (.8 + .2 * np.sin(xx / 97. + k))[..., None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); spots = [60 + i * 104 + int(r.integers(-14, 14)) for i in range(6)]
    for y in (96, 138): # shelves with jars and bottles
        d.rectangle([330, y + 34, 610, y + 39], fill=(74, 42, 26)); [d.rounded_rectangle([x, y + 34 - h, x + 8, y + 34], 3, fill=[(60, 84, 52), (140, 84, 34), (196, 160, 96), (90, 40, 30), (168, 176, 170)][int(r.integers(0, 5))]) for x in range(338, 602, 12) for h in [int(r.integers(14, 30))] if r.random() < .85]
    [d.rounded_rectangle([x, 74, x + 74, 150], 4, fill=c_, outline=(70, 44, 28), width=5) for x, c_ in ((34, (38, 74, 82)), (134, (150, 60, 40)), (232, (204, 176, 120)))]; d.rectangle([330, 196, 620, 300], fill=(98, 58, 36)); d.rectangle([326, 188, 624, 200], fill=(212, 180, 134))
    for x in (40, 118, 196, 268, 380, 470, 560): # guests, soft and dark
        if r.random() < .82: y = 186 + int(r.integers(-10, 12)); c_ = [(52, 40, 58), (90, 44, 34), (42, 62, 66), (120, 92, 56), (66, 30, 40)][int(r.integers(0, 5))]; d.ellipse([x - 24, y + 24, x + 24, y + 124], fill=c_); d.ellipse([x - 12, y - 6, x + 12, y + 24], fill=(116, 76, 54)); d.pieslice([x - 13, y - 9, x + 13, y + 18], 180, 360, fill=(26, 18, 16))
    [(d.rectangle([x, 250, x + 76, 257], fill=(120, 74, 44)), d.rectangle([x + 34, 257, x + 42, 320], fill=(60, 38, 26))) for x in (62, 214)]; im = im.filter(ImageFilter.GaussianBlur(2.2)); a = np.asarray(im).astype(float); glow = sum(np.exp(-((xx - x) ** 2 + (yy - 46) ** 2) / (2 * 34. ** 2)) for x in spots); core = sum(np.exp(-((xx - x) ** 2 + (yy - 46) ** 2) / (2 * 8. ** 2)) for x in spots); a += glow[..., None] * np.array([120, 84, 40]) + core[..., None] * 160; al = 188 - 70 * glow.clip(0, 1) - 118 * core.clip(0, 1)
    im = Image.fromarray(np.dstack([a.clip(0, 255), al.clip(0, 255)]).astype(np.uint8), 'RGBA'); d = ImageDraw.Draw(im); [d.line([x, 0, x, 38], fill=(30, 20, 16, 255), width=3) for x in spots]; [d.rectangle([x, 0, x + 12, H_], fill=(34, 24, 20, 255)) for x in (0, 206, 418, 628)]; [d.rectangle([0, y, W, y + 9], fill=(34, 24, 20, 255)) for y in (0, 262, 311)]; d.rectangle([408, 150, 413, 236], fill=(190, 160, 110, 255)); return fin(im)
[place(f'cafe{k}', cafe(k)) for k in range(3)]; place('winlit', win(128, 160, False, True, 1))
save('jaipur')
