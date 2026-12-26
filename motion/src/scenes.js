// "Six gears": every scene of the reel. b is the beat (15 pictures); see STORY.md
import { W, H, CX, CY, BEAT, TAU, C, CAP, clamp, lerp, inv, mod, hash, E, bez, step, spring, wob, kick, tr, mix, glyph, layout, fit, trace, text, ground } from './kit.js'
import { pic, shot, outline, spots } from './pics.js'
const sec = (b) => b * BEAT, F = (b, at, n) => clamp(Math.floor((b - at) * 15 + 1e-6), 0, n - 1)
const SIZE = { SPIN: [1620, 1000], PAINT: [1620, 1400], EIGHT: [1620, 1400], PARTS: [1240, 1920], BACK: [1080, 1920], TOP: [1620, 2700] }

// ---- small helpers
const disc = (ctx, x, y, r, color) => { if (r <= 0) return; ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill() }
const box = (ctx, x, y, w, h, color, r = 0) => { ctx.fillStyle = color; if (!r) return ctx.fillRect(x, y, w, h); ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fill() }
function line(ctx, x0, y0, x1, y1, w, color, p = 1) { if (p <= 0) return; ctx.strokeStyle = color; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(lerp(x0, x1, p), lerp(y0, y1, p)); ctx.stroke() }
function car(ctx, dir, i, x, y, s = 1, { r = 0, a = 1, drop = 0, from = '#000' } = {}) { const p = pic(dir, i), [w, h] = SIZE[dir]; if (!p || a <= 0) return; ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); if (r) ctx.rotate(r); if (drop) { ctx.shadowColor = `rgb(10 10 14 / ${drop})`; ctx.shadowBlur = 34; ctx.shadowOffsetX = 26; ctx.shadowOffsetY = 34 } ctx.drawImage(p, -w * s / 2, -h * s / 2, w * s, h * s); ctx.restore() }
// words come up letter by letter and leave upwards
function say(ctx, str, x, y, o, b, b0, b1 = 99) { if (b < b0 || b > b1 + .4) return; const s = o.size, gap = o.gap ?? .03; return text(ctx, str, x, y, { wg: 1, ...o, each: (l, L) => { const t = E.out((b - b0 - l.i * gap) / .55), u = E.in(clamp((b - b1 - l.i * gap * .4) / .3)); return { dy: (1 - t) * s * .75 - u * s * .7, a: clamp(t * 2.2) * (1 - u), sy: 1 + .5 * (1 - t) } } }) }
const fitted = new Map(), wide = (str, width, size) => { const k = str + width + '_' + size; if (!fitted.has(k)) fitted.set(k, fit(str, width, { size, wg: 1 })); return fitted.get(k) }   // the letter width that fills a space
const counts = (v) => Math.round(v).toLocaleString('en-IN')

// ---------------------------------------------------------------- the lever and its gate: R, 1-2, 3-4, 5-6
const COLS = [0, 1, 2, 3], POS = { N: [2, 0], 1: [1, -1], 2: [1, 1], 3: [2, -1], 4: [2, 1], 5: [3, -1], 6: [3, 1], R: [0, -1] }
const MOVES = [[5, 'N', 1, 1], [14.55, 1, 2, .8], [20.55, 2, 3, .8], [26.55, 3, 4, .8], [34.55, 4, 5, .8], [42.55, 5, 6, .8], [49.3, 6, 'R', 1.05]]
export function lever(b) {                                                          // where the ball is, in columns and rows
  let p = POS.N; for (const [t, a, z, d] of MOVES) { if (b < t) break; const u = clamp((b - t) / d), A = POS[a], Z = POS[z], out = E.io(clamp(u / .36)), over = E.io(clamp((u - .30) / .40)), into = E.back(clamp((u - .62) / .38)); p = A[0] === Z[0] ? [A[0], lerp(A[1], Z[1], E.back(u))] : u >= 1 ? Z : [lerp(A[0], Z[0], over), u < .5 ? A[1] * (1 - out) : Z[1] * into] } return p
}
export function gate(ctx, x, y, sx, sy, w, color, { p = 1, nums = 0, size = 0 } = {}) {      // x, y: the middle of column 1-2 and the neutral line
  ctx.lineCap = 'round'; ctx.strokeStyle = color; ctx.lineWidth = w; const at = (c) => x + (c - 1) * sx
  ctx.beginPath(); ctx.moveTo(at(1.5) - 1.5 * sx * p, y); ctx.lineTo(at(1.5) + 1.5 * sx * p, y); ctx.stroke()
  for (const c of COLS) { const q = clamp(p * 1.9 - .9 + (1.5 - Math.abs(c - 1.5)) * .2); if (q <= 0) continue; ctx.beginPath(); ctx.moveTo(at(c), y - sy * q); ctx.lineTo(at(c), y + (c ? sy * q : 0)); ctx.stroke() }
  if (nums) for (const [k, [c, r]] of Object.entries(POS)) if (r) { const i = k === 'R' ? 0 : +k, t = spring(sec(nums - i * .09), 2.4, 8); if (t > .01) text(ctx, k, at(c), y + r * (sy + size * 1.2) + size * CAP / 2, { size: size * t, wd: 110, wg: 1, align: .5, color }) }
}
const ballAt = (b, x, y, sx, sy) => { const [c, r] = lever(b); return [x + (c - 1) * sx, y + r * sy] }

// the chapter mark: a small gate that shifts with the film, and what this gear is about
const NAMES = { paints: ['1', 'Colour'], size: ['2', 'Size'], engine: ['3', 'Engine'], parts: ['4', 'Parts'], roads: ['5', 'Roads'], website: ['6', 'Website'], back: ['R', 'Reverse'] }
let light = false                                                                   // set by a scene: its ground is light, so the mark is dark
export function chapter(ctx, b, scene) {
  const n = NAMES[scene.name]; if (!n) return; if (scene.plate?.(b)) box(ctx, 70, 240, 330 + layout(n[1], { size: 78, wd: 92, wg: .62 }).width - 14, 152, scene.plate(b), 40); const ink = scene.mark ? scene.mark(b) : C.milk, ball = ink === C.ink ? (scene.ball ?? C.cherry) : C.amber, x = 128, y = 316, sx = 34, sy = 40
  gate(ctx, x, y, sx, sy, 11, ink); const [bx, by] = ballAt(b, x, y, sx, sy); disc(ctx, bx, by, 17, ball)
  text(ctx, n[0], 270, y + 27, { size: 78, wd: 120, wg: 1, color: ink }); text(ctx, n[1], n[0] === 'R' ? 362 : 344, y + 27, { size: 78, wd: 92, wg: .62, color: ink })
}

// ---------------------------------------------------------------- 0 to 4: the name, and the car whips round in front of it
const ROWS = [...'VIRTUS'].map((c, i) => { const row = i < 3 ? 'VIR' : 'TUS', size = 696, wd = wide(row, 940, size), L = layout(row, { size, wd, wg: 1 }), l = L[i % 3]; return { x: CX - L.width / 2 + l.x, y: i < 3 ? 730 : 1230, size, wd } })
const ONE = (() => { const size = 452, wd = 50, L = layout('VIRTUS', { size, wd, wg: 1, track: .012 }); return [...L].map((l) => ({ x: CX - L.width / 2 + l.x, y: 700, size, wd })) })()
export function hook(ctx, b) {
  ground(ctx, C.amber); const m = step(b, 1.95, 2.6, bez(.7, 0, .1, 1))
  ;[...'VIRTUS'].forEach((c, i) => {
    const at = i < 3 ? -.42 + i * .13 : .72 + (i - 3) * .13, t = clamp((b - at) / .5), drop = E.out(t), hit = kick(sec(b - at - .22), 3.2, 9) * (t > .4 ? 1 : 0), A = ROWS[i], Z = ONE[i], u = clamp(m * 1.25 - i * .05), e = E.soft(u), size = lerp(A.size, Z.size, e), wd = lerp(A.wd, Z.wd, e), x = lerp(A.x, Z.x, e), y = lerp(A.y, Z.y, e), g = glyph(c, wd, 1), k = size / 2000, sy = 1 - .10 * hit, dir = i < 3 ? -1 : 1
    if (t <= 0) return; ctx.save(); if (i > 2 && !m) { ctx.beginPath(); ctx.rect(0, 0, W, 1246); ctx.clip() } ctx.fillStyle = C.ink; ctx.beginPath(); trace(ctx, g, (px, py) => [x + px * k, y - py * k * sy + (1 - drop) * (i < 3 ? 900 : 620) * dir]); ctx.fill(); ctx.restore()
  })
  const s = lerp(.55, .86, E.out((b + .5) / 2)) * lerp(1, 1.13, step(b, 2, 3.2, E.back)), y = lerp(1330, 1215, step(b, 1.95, 2.7)) + 900 * (1 - E.out((b + .22) / 1.1)); car(ctx, 'SPIN', F(b, 0, 60), CX + 8, y, s * (1 + .012 * kick(sec(b - 2), 3, 7) * (b > 2 ? 1 : 0)))
  say(ctx, 'in six gears.', CX, 846, { size: 118, wd: 96, align: .5, color: C.ink }, b, 2.55, 9)
}

// ---------------------------------------------------------------- 4 to 6: the room folds into a ball, the gate draws itself round it
const BIG = [CX - 118, 960, 236, 330]
export function intoBall(ctx, b, old, next) { next(); const r = lerp(1250, 74, step(b, 3.98, 4.75, bez(.6, 0, .1, 1))), [x, y] = ballAt(b, ...BIG); if (b < 4.75) { ctx.save(); ctx.beginPath(); ctx.arc(lerp(CX, x, step(b, 4, 4.7)), lerp(CY, y, step(b, 4, 4.7)), r, 0, TAU); ctx.clip(); old(); ctx.fillStyle = C.amber; ctx.globalAlpha = step(b, 4.05, 4.4); ctx.fillRect(0, 0, W, H); ctx.restore() } }
export function gateway(ctx, b) {
  ground(ctx, C.ink); gate(ctx, ...BIG, 50, '#3A3B44', { p: step(b, 4.3, 5.0, E.out), nums: b - 4.62, size: 132 }); const [x, y] = ballAt(b, ...BIG)
  const n = lever(b), on = step(b, 5.75, 5.95); if (on) { ctx.globalAlpha = on; text(ctx, '1', x, BIG[1] - BIG[3] - 132 * 1.2 + 132 * CAP / 2, { size: 132 * (1 + .25 * kick(sec(b - 5.85), 2, 7)), wd: 110, wg: 1, align: .5, color: C.amber }); ctx.globalAlpha = 1 }
  if (b > 4.7) disc(ctx, x, y, 74, C.amber)
}
export function outOfBall(ctx, b, old, next) { old(); const [x, y] = ballAt(b, ...BIG), r = 1900 * step(b, 6, 6.62, bez(.5, 0, .3, 1)); if (r > 4) { ctx.save(); ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.clip(); next(); ctx.restore() } }

// ---------------------------------------------------------------- 6 to 15: gear 1, a paint and its room on every beat, then all eight
const PAINT = [['Wild Cherry Red', 'CHERRY', C.cherry], ['Lava Blue', 'LAVA', C.lava], ['Candy White', 'CANDY', C.white], ['Sapphire Blue', 'SAPPHIRE', C.sapphire], ['Carbon Steel Grey', 'CARBON', C.carbon], ['Reflex Silver', 'SILVER', C.silver], ['Deep Black Pearl', 'PEARL', C.black]]
const pale = (k) => k === 2 || k === 5
function room(ctx, k, b) {
  const [name, word, col] = PAINT[k], u = b - 6 - k, side = k % 2 ? -1 : 1; ground(ctx, col); const size = 640, wd = wide(word, 1010, size), L = layout(word, { size, wd, wg: 1 }), sx = Math.min(1.3, 1010 / L.width), tone = pale(k) ? mix(col, C.ink, .13) : mix(col, C.milk, k === 6 ? .14 : .2)
  ctx.fillStyle = tone; for (const l of L) { const t = E.out((u + .06 - l.i * .035) / .5); ctx.beginPath(); trace(ctx, l.g, (px, py) => [CX + (l.x + px * l.k - L.width / 2) * sx + (1 - t) * 700 * side, 850 - py * l.k * 1.0]); ctx.fill() }
}
export function paints(ctx, b) {
  if (b < 13.4) {
    const k = clamp(Math.floor(b - 6 + 1e-6), 0, 6), u = b - 6 - k, r = k && u < .42 ? 1500 * E.soft(u / .40) : 1e4; if (k && r < 1500) { room(ctx, k - 1, b); ctx.save(); ctx.beginPath(); ctx.arc(CX, 1000, r, 0, TAU); ctx.clip(); room(ctx, k, b); ctx.restore() } else room(ctx, k, b)
    const z = clamp((b - 6) / 7), near = .86 + .316 * z - .406 * z * z; car(ctx, 'PAINT', F(b, 6, 105), CX + lerp(-45, 25, z), 1000, near * (1 + .03 * kick(sec(u), 1.6, 8)), { drop: .22 }); say(ctx, PAINT[k][0], CX, 1590, { size: 84, wd: 92, align: .5, gap: .012, color: pale(k) ? C.ink : C.milk }, b, 6 + k + .02)
  }
  if (b >= 12.95) {
    const COL = [C.white, C.silver, C.carbon, C.black, C.cherry, C.lava, C.sapphire, C.steel], c = lerp(-2, 9.4, E.sine(inv(13.55, 15.1, b))), q = COL.map((_, i) => 1 + 2.6 * Math.exp(-(((i - c) / 1.05) ** 2)) * step(b, 13.5, 13.8)), sum = q.reduce((a, v) => a + v, 0); let x = 0
    COL.forEach((col, i) => { const w = q[i] / sum * W, t = step(b, 12.95 + (i % 2 ? 7 - i : i) * .035, 13.35 + (i % 2 ? 7 - i : i) * .035, E.out), dy = (1 - t) * H * (i % 2 ? 1 : -1); if (t > 0) { ctx.save(); ctx.beginPath(); ctx.rect(x - .4, dy, w + .8, H); ctx.clip(); ctx.fillStyle = col; ctx.fillRect(x - .4, dy, w + .8, H); car(ctx, 'EIGHT', i, CX + 25, 1000 + dy, .77, { drop: .2 }); ctx.restore() } x += w })
    const p = step(b, 13.35, 13.8, E.back); if (p > 0) { const w = 860, y = 1424; ctx.save(); ctx.translate(CX, y + 74); ctx.scale(p, p); box(ctx, -w / 2, -74, w, 148, C.amber, 74); text(ctx, 'Eight colours.', 0, 33, { size: 96, wd: 96, wg: 1, align: .5, color: C.ink }); ctx.restore() }
  }
}
paints.mark = (b) => b < 13.1 ? (pale(clamp(Math.floor(b - 6.14), 0, 6)) ? C.ink : C.milk) : C.ink
paints.plate = (b) => b > 13.1 ? C.milk : null

// ---------------------------------------------------------------- 15 to 21: gear 2, one line draws the car, rulers measure it
const M = 222, SX = 660, SY = 958, LINE = outline.line.map(([x, y]) => [SX + x * M, SY + y * M]), NOSE = SY + outline.box[1] * M, TAIL = SY + outline.box[3] * M
export function size(ctx, b) {
  ground(ctx, C.milk); ctx.strokeStyle = '#DDD9CF'; ctx.lineWidth = 2; const g = 111; ctx.beginPath(); for (let x = SX % g; x < W; x += g) { ctx.moveTo(x, 0); ctx.lineTo(x, H) } for (let y = SY % g; y < H; y += g) { ctx.moveTo(0, y); ctx.lineTo(W, y) } ctx.stroke()
  const d = step(b, 15.05, 16.75, bez(.5, 0, .25, 1)), n = LINE.length, scan = step(b, 16.6, 17.6, E.soft), yc = lerp(NOSE - 30, TAIL + 40, scan), pulse = 1 + .012 * kick(sec(b - 18), 2.5, 8) * (b > 18 ? 1 : 0)
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, yc); ctx.clip(); const s = M / outline.m * 2700 / 2700; car(ctx, 'TOP', 1, SX, SY, s * pulse, { drop: .28 }); ctx.restore()
  const e = d * n, N = Math.floor(e); if (N > 1 && scan < 1) { ctx.save(); ctx.beginPath(); ctx.rect(0, yc, W, H); ctx.clip(); ctx.strokeStyle = C.ink; ctx.lineWidth = 9; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(...LINE[0]); for (let i = 1; i < N; i++) ctx.lineTo(...LINE[i]); if (d >= 1) ctx.closePath(); ctx.stroke(); ctx.restore() }
  if (d < 1 && N > 0) disc(ctx, ...LINE[Math.min(n - 1, N)], 26, C.cherry); if (scan > 0 && scan < 1) line(ctx, SX - 330, yc, SX + 330, yc, 7, C.cherry)
  // length: a ruler down the left side
  const x = SX - 268, tick = (y, l) => line(ctx, x - l, y, x, y, 5, C.ink); if (scan > 0) { line(ctx, x, NOSE, x, lerp(NOSE, TAIL, scan), 7, C.ink); for (let k = 0; k <= 45; k++) { const y = NOSE + k * .1 * M; if (y < yc) tick(y, k % 10 === 0 ? 52 : k % 5 === 0 ? 34 : 20) } if (scan >= 1) tick(TAIL, 52) }
  const up = (str, x, size, wd, a, color = C.ink) => { ctx.save(); ctx.translate(x, SY); ctx.rotate(-TAU / 4); ctx.globalAlpha = a; text(ctx, str, 0, 0, { size, wd, wg: 1, align: .5, color }); ctx.restore() }
  if (scan > .02) up(counts(4561 * scan) + ' mm', x - 86, 176, 96, clamp(scan * 6))
  // width: under the tail
  const w = step(b, 17.95, 18.5, E.out), hw = .876 * M, y = TAIL + 48; if (w > 0) { line(ctx, SX - hw * w, y, SX + hw * w, y, 7, C.ink); for (const q of [-1, 1]) line(ctx, SX + q * hw * w, y - 24, SX + q * hw * w, y + 24, 7, C.ink); say(ctx, '1,752 mm', SX, y + 104, { size: 98, wd: 96, align: .5, color: C.ink }, b, 18.05) }
  // from wheel to wheel
  const v = step(b, 18.95, 19.5, E.out), hv = 1.3255 * M, x2 = SX + 262; if (v > 0) { line(ctx, x2, SY - hv * v, x2, SY + hv * v, 7, C.cherry); for (const q of [-1, 1]) { line(ctx, x2 - 24, SY + q * hv * v, x2 + 24, SY + q * hv * v, 7, C.cherry); ctx.setLineDash([12, 12]); line(ctx, SX - 180, SY + q * hv, x2 - 30, SY + q * hv, 5, C.milk, v); ctx.setLineDash([]) } up('2,651 mm', x2 + 118, 112, 96, v, C.cherry) }
}
size.mark = () => C.ink

// ---------------------------------------------------------------- 21 to 27: gear 3, the letters T S I are three pistons
const turnsAt = (b) => { const t = Math.max(0, b - 20.4); return t < 4.4 ? .62 * t + .05 * t * t : 3.696 + 1.06 * (t - 4.4) + .42 * (t - 4.4) ** 2 }       // turns of the crank
export function engine(ctx, b) {
  ground(ctx, C.lava); const deep = mix(C.lava, C.ink, .42), top = 462, foot = 1180, w = 288, gap = 28, x0 = CX - (3 * w + 2 * gap) / 2, turns = turnsAt(b), rev = step(b, 25.4, 26.8), sh = rev * 5 * Math.sin(b * 61)
  ;[...'TSI'].forEach((c, i) => {
    const x = x0 + i * (w + gap), a = turns - i / 3, ph = mod(a, 1), crank = (1 - Math.cos(TAU * ph)) / 2, head = top + 74, py = head + 24 + 318 * crank, fire = mod(Math.floor(a + 1e-9), 1) === 0 ? Math.exp(-ph * 5.2) * (a > 0 ? 1 : 0) : 0, into = step(b, 20.7 + i * .12, 21.35 + i * .12, E.out), dy = (1 - into) * 500
    ctx.save(); ctx.translate(sh, 0); box(ctx, x, top, w, foot - top, deep, 26); ctx.save(); ctx.beginPath(); ctx.roundRect(x + 14, top + 14, w - 28, foot - top - 28, 16); ctx.clip()
    const gas = (py - top - 14) * clamp(fire * 1.7); ctx.fillStyle = C.amber; ctx.fillRect(x + 14, top + 14, w - 28, gas); if (fire > .55) { ctx.fillStyle = C.milk; ctx.fillRect(x + 14, top + 14, w - 28, gas * (fire - .55) * 2) }
    const g = glyph(c, c === 'I' ? 150 : 100, 1), k = (w - 52) / g.a, xs = g.c.flat().map((p) => p[0]), lo = Math.min(...xs), hi = Math.max(...xs), full = c === 'I' ? .56 : 1, wd = (w - 52) * full, hgt = foot - 26 - py; ctx.fillStyle = C.milk; ctx.beginPath(); trace(ctx, g, (px, q) => [x + w / 2 + ((px - lo) / (hi - lo) - .5) * wd, foot - 26 - clamp(q / 1350, -.02, 1.02) * hgt + dy]); ctx.fill(); ctx.restore()
    disc(ctx, x + w / 2, top - 2, 15 + 9 * fire, fire > .2 ? C.amber : C.milk); ctx.restore()
  })
  const o = { size: 104, wd: 96, align: .5, color: C.milk }; say(ctx, 'Three cylinders.', CX, 1330, o, b, 21.35, 22.75); say(ctx, 'Turbo petrol.', CX, 1456, { ...o, color: C.amber }, b, 21.75, 22.75)
  const big = (n, unit, word, b0, b1) => { if (b < b0 || b > b1 + .4) return; const p = E.out((b - b0) / .9), out = E.in(clamp((b - b1) / .3)), t = spring(sec(b - b0), 2, 7), str = counts(n * p) + ' ' + unit; ctx.save(); ctx.globalAlpha = 1 - out; ctx.translate(0, -out * 120); text(ctx, word, CX - 440, 1286, { size: 74, wd: 92, wg: .62, color: C.milk }); ctx.save(); ctx.translate(CX - 440, 1552); ctx.scale(1, t); text(ctx, str, 0, 0, { size: 318, wd: wide(counts(n) + ' ' + unit, 880, 318), wg: 1, color: C.amber }); ctx.restore(); ctx.restore() }
  big(115, 'PS', 'Power', 23.05, 24.75); big(178, 'Nm', 'Torque', 25.05, 30)
}

// ---------------------------------------------------------------- 27 to 35: gear 4, it flies apart and comes back
const TAGS = [['Body', 'Body', 700, 470, 28.6], ['Seats', 'Seats', 806, 840, 29.0], ['Engine', 'Engine', 96, 912, 29.4], ['Doors', 'Doors', 818, 1330, 29.8], ['Wheels', 'Wheels', 352, 1404, 30.2]]
export function parts(ctx, b) {
  ground(ctx, C.amber); const i = F(b, 27, 120), t = b - 28, open = t > 0 ? 1 - Math.exp(-3.2 * t) : 0, shut = step(b, 33, 34.25), ring = (open * (1 - shut)); for (const [r, a] of [[620, .10], [450, .16], [280, .24]]) disc(ctx, CX, 900, r * ring * (1 + .05 * Math.sin(b * 1.3 + r)), mix(C.amber, C.milk, a * 2.4))
  const s = .97 * (1 + .03 * kick(sec(b - 34.3), 2.4, 7) * (b > 34.3 ? 1 : 0)), y = 902; car(ctx, 'PARTS', i, CX, y, s)
  for (const [word, k, x_, ty, at] of TAGS) {
    const q = step(b, at, at + .35, E.out) * (1 - step(b, 32.5, 32.8, E.in)); if (q <= 0) continue; const f = clamp((b - 27) * 15, 0, 119), j = Math.floor(f), P = spots[k], [u, v] = [0, 1].map((n) => lerp(P[j][n], P[Math.min(119, j + 1)][n], f - j)), px = CX + (u - .5) * 1240 * s, py = y + (v - .5) * 1920 * s, L = layout(word, { size: 70, wd: 96, wg: 1 }), w = L.width + 44, x = Math.min(x_, 1000 - w), ex = clamp(px, x + 10, x + w - 10), below = py > ty, ey = below ? ty + 22 : ty - 72
    line(ctx, px, py, ex, ey, 6, C.ink, q); disc(ctx, px, py, 13 * q, C.ink); ctx.save(); ctx.globalAlpha = clamp(q * 2 - 1); box(ctx, x, ty - 74, w, 98, C.ink, 14); text(ctx, word, x + 22, ty, { size: 70, wd: 96, wg: 1, color: C.milk }); ctx.restore()
  }
  if (b > 28) { const n = counts(486 * E.out(t / 2.2) * (1 - step(b, 33, 34.2)) + 1 * step(b, 33, 34.2)), one = b > 34.2; say(ctx, 'in this 3D model', CX, 1604, { size: 66, wd: 96, wg: .62, align: .5, gap: .01, color: C.ink }, b, 28.5, 33.6); text(ctx, one ? 'One car.' : n + ' parts.', CX, 1530, { size: 120 * (one ? 1 + .1 * kick(sec(b - 34.2), 2.4, 7) : 1), wd: 96, wg: 1, align: .5, color: C.ink }) }
}
parts.mark = () => C.ink; parts.ball = C.milk

// ---------------------------------------------------------------- 35 to 43: gear 5, from above, the road carries the names
const PLACES = [['JAIPUR', '#E08A78'], ['LADAKH', '#C2A987'], ['MUMBAI', '#17518A'], ['KUTCH', '#E9E5DB'], ['DELHI', '#4C8B52']], L0 = 230, R0 = W - L0, REST = 745
const STOPS = [35.15, 36.45, 37.75, 39.05, 40.35, 41.65]                             // the car reaches a name on these beats
const went = (b) => { let y = 0; STOPS.forEach((t, k) => { if (k) y += 2330 * step(b, t - .55, t + .3, bez(.55, 0, .12, 1)) }); return y + (b - 35) * 95 }, MARK = STOPS.map((t) => went(t + .3))
function verge(ctx, k, y, h, side) {                                                // a strip beside the road, seen from above; x runs from the kerb outwards
  const X = (x) => side > 0 ? R0 + x : L0 - x, dot = (x, yy, r, c) => disc(ctx, X(x), y + yy, r, c), col = PLACES[k][1]; ctx.fillStyle = col; ctx.fillRect(side > 0 ? R0 : 0, y - 1, L0, h + 2)
  if (k === 0) { const a = mix(col, C.cherry, .35), l = mix(col, C.milk, .5); for (let j = 0; j < h / 230; j++) { const q = y + j * 230 + 115; ctx.fillStyle = a; ctx.fillRect(side > 0 ? R0 + 42 : 0, q - 96, L0 - 42, 192); for (const m of [-48, 48]) { ctx.fillStyle = l; ctx.beginPath(); const x = X(96); ctx.moveTo(x, q + m - 32); ctx.arc(x, q + m, 32, -TAU / 4, TAU / 4, side < 0); ctx.lineTo(X(60), q + m + 32); ctx.lineTo(X(60), q + m - 32); ctx.fill() } for (let d = -3; d < 4; d++) dot(170, d * 27 + (q - y), 8, l) } }
  if (k === 1) { ctx.lineWidth = 6; for (let j = 0; j < 9; j++) for (let r = 0; r < 5; r++) { const q = y + (j + .5) * h / 9 + 60 * hash(j + side); ctx.strokeStyle = mix(col, r > 2 ? C.milk : '#6E5638', r > 2 ? .75 : .18 + r * .08); ctx.beginPath(); ctx.ellipse(X(230), q, 165 - r * 34, 128 - r * 27, hash(j * 3) * .6, 0, TAU); ctx.stroke() } }
  if (k === 2) { if (side > 0) { ctx.strokeStyle = mix(col, C.milk, .3); ctx.lineWidth = 6; for (let r = 0; r < 4; r++) { ctx.beginPath(); for (let q = 0; q <= h; q += 20) { const x = X(74 + r * 46 + 13 * Math.sin(q * .021 + r * 1.7)); q ? ctx.lineTo(x, y + q) : ctx.moveTo(x, y) } ctx.stroke() } for (let q = 35; q < h; q += 86) dot(26, q, 11, '#FFE2A6') } else { ctx.fillStyle = '#122A48'; ctx.fillRect(0, y - 1, L0, h + 2); for (let j = 0; j < h / 170; j++) { const w = 100 + 70 * hash(j * 7.1); ctx.fillStyle = '#24446C'; ctx.fillRect(L0 - 44 - w, y + j * 170 + 16, w, 138); for (let m = 0; m < 9; m++) if (hash(j * 31 + m) > .35) { ctx.fillStyle = '#FFD27A'; ctx.fillRect(L0 - 44 - w + 14 + (m % 3) * (w - 28) / 3, y + j * 170 + 32 + Math.floor(m / 3) * 40, 20, 24) } } } }
  if (k === 3) { ctx.strokeStyle = mix(col, '#8D8877', .42); ctx.lineWidth = 5; const s = 62; for (let r = -1; r < h / (s * 1.5) + 1; r++) for (let c = 0; c < 4; c++) { const cx = X(c * s * 1.732 + (r & 1 ? s * .866 : 0) + 30), cy = y + r * s * 1.5; ctx.beginPath(); for (let a = 0; a < 7; a++) { const an = a * TAU / 6 + TAU / 12; ctx[a ? 'lineTo' : 'moveTo'](cx + Math.cos(an) * s, cy + Math.sin(an) * s) } ctx.stroke() } }
  if (k === 4) { ctx.fillStyle = '#C46A48'; ctx.fillRect(side > 0 ? R0 + 30 : L0 - 78, y - 1, 48, h + 2); for (let j = 0; j < h / 150; j++) { const q = j * 150 + 75, r = 58 + 12 * hash(j); dot(160, q + 10, r, '#2D6237'); dot(152, q, r * .86, '#6BAF5E'); dot(140, q - 12, r * .42, '#93CB7C') } }
}
export function roads(ctx, b) {
  const y0 = went(b), car_ = 1150; ground(ctx, PLACES[0][1])
  for (let k = 0; k < 6; k++) { const at = MARK[k], up = k < 5 ? MARK[k + 1] : at + 3000, y = y0 - (up - 1420) + REST, h = up - at, lo = k ? 0 : 1500; if (y > H || y + h + lo < 0) continue; ctx.save(); ctx.beginPath(); ctx.rect(0, y - 1, W, h + lo + 2); ctx.clip(); for (const q of [-1, 1]) verge(ctx, Math.min(k, 4), y, h + lo, q); ctx.restore() }
  box(ctx, L0, -5, R0 - L0, H + 10, '#2A2B31'); for (const x of [L0 + 16, R0 - 16]) line(ctx, x, -5, x, H + 5, 8, C.milk)
  for (let y = mod(y0, 260) - 260; y < H; y += 260) box(ctx, CX - 6, y, 12, 130, '#6B6C75')
  const paint = (word, y, hgt, color) => { const o = { size: 240, wg: .82, track: .035 }, wd = clamp(fit(word, 530, o), 50, 150), g = layout(word, { ...o, wd }), sx = 530 / g.width; box(ctx, L0 + 28, y - hgt - 30, R0 - L0 - 56, hgt + 60, '#2A2B31'); ctx.fillStyle = color; ctx.beginPath(); for (const l of g) trace(ctx, l.g, (px, py) => [CX + (l.x + px * l.k - g.width / 2) * sx, y - py / 1350 * hgt]); ctx.fill() }
  STOPS.forEach((t, k) => { const y = y0 - MARK[k] + REST; if (y < -100 || y > H + 700) return; if (k < 5) paint(PLACES[k][0], y, 330, C.milk); else { paint('13', y - 172, 158, C.amber); paint('ROADS', y, 140, C.amber) } })
  const v = went(b + .05) - went(b - .05), x = CX + 74 * Math.sin((b - 35) * 1.55), lean = .17 * Math.cos((b - 35) * 1.55) * clamp(v / 160 + .25), s = 146 / outline.m; car(ctx, 'TOP', 0, x, car_ - clamp(v / 9, 0, 46), s, { r: lean, drop: .55 })
}
roads.mark = () => C.milk; roads.plate = () => C.ink

// ---------------------------------------------------------------- 43 to 50: gear 6, it is a website
export function website(ctx, b) {
  const q = Math.floor(b * 15 + 1e-6) / 15 + 1e-6;                                    // the picture this frame shows: the same one while the shutter is open
  ground(ctx, C.cherry); const up = E.out((b - 43.1) / 1.1), out = step(b, 45.4, 46.2, E.back) * (1 - step(b, 47.05, 47.6, E.io)), w = 560, h = w * 844 / 390, x = CX, y = lerp(2700, 1160, up) + 26 * out, r = lerp(.24, -.035, up) + .035 * Math.sin(b * .9)
  ctx.save(); ctx.translate(x, y); ctx.rotate(r); ctx.shadowColor = 'rgb(40 0 8 / .5)'; ctx.shadowBlur = 70; ctx.shadowOffsetY = 50; box(ctx, -w / 2 - 17, -h / 2 - 17, w + 34, h + 34, '#0B0B0E', 82); ctx.shadowColor = 'transparent'; box(ctx, -w / 2 - 12, -h / 2 - 12, w + 24, h + 24, '#23242A', 78); box(ctx, -w / 2 - 7, -h / 2 - 7, w + 14, h + 14, '#08080A', 73)
  ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 66); ctx.clip(); const drive = b > 47.3, p = drive ? shot('m_drive', clamp((q - 47.3) * 15 + 2, 0, 59)) : shot('m_turn', clamp((q - 43.6) * 30, 0, 59)); if (p) ctx.drawImage(p, -w / 2, -h / 2, w, h); const fl = b > 47.2 && b < 47.55 ? 1 - Math.abs(b - 47.32) / .22 : 0; if (fl > 0) { ctx.globalAlpha = clamp(fl); ctx.fillStyle = C.milk; ctx.fillRect(-w / 2, -h / 2, w, h) } ctx.restore()
  if (out > .005) { const i = clamp(15 + (q - 45.4) * 15, 15, 59), s = lerp(.30, .98, out); car(ctx, 'SPIN', i, lerp(x, CX + 4, out), lerp(y - 60, 1190, out), s, { a: clamp(out * 5), drop: .45 * out }) }
  const o = { size: 118, wd: 90, color: C.milk, align: .5, gap: .018 }; say(ctx, 'It is a website.', CX, 500, o, b, 43.3, 45.3); say(ctx, 'Walk around it.', CX, 500, o, b, 45.55, 47.05); say(ctx, 'Now drive it.', CX, 500, o, b, 47.4)
}
website.mark = () => C.milk

// ---------------------------------------------------------------- 50 to 53: reverse, back to the start
export function back(ctx, b) {
  ground(ctx, C.milk); const t = spring(sec(b - 50.05), 2, 7); ctx.save(); ctx.translate(CX, 1290); ctx.scale(1, clamp(t, 0, 1.3)); const g = glyph('R', 150, 1), k = 1000 / g.a, sy = 860 / 1350; ctx.fillStyle = '#E3DED2'; ctx.beginPath(); trace(ctx, g, (x, y) => [x * k - 500, -y * sy]); ctx.fill(); ctx.restore()
  say(ctx, 'R is for replay.', CX, 520, { size: 118, wd: 92, align: .5, gap: .018, color: C.ink }, b, 50.2, 52.2); car(ctx, 'BACK', F(b, 50, 45), CX, CY, 1.17 ** clamp((b - 50) * 15 - 44.5, 0, 9))
}
back.mark = () => C.ink
export function dark(ctx, b, old, next) { old(); const r = 1200 * step(b, 53, 53.55, bez(.5, 0, .3, 1)); if (r > 2) { ctx.save(); ctx.beginPath(); ctx.arc(CX, CY + 40, r, 0, TAU); ctx.clip(); next(); ctx.restore() } }

// ---------------------------------------------------------------- 53 to 60: who made it, where it is; the ball becomes the first room again
const FIRST = { size: 262, wg: 1, wd: wide('Krishna', 840, 262) }, LAST = { size: 262, wg: 1, wd: wide('Mathur', 760, 262) }
export function name(ctx, b) {
  ground(ctx, C.ink); const o = { color: C.milk }, x = 100; say(ctx, 'Made by', x, 470, { ...o, size: 76, wd: 96, wg: .62 }, b, 53.35); say(ctx, 'Krishna', x - 6, 706, { ...o, ...FIRST }, b, 53.5); say(ctx, 'Mathur', x - 6, 912, { ...o, ...LAST }, b, 53.75)
  say(ctx, '3D, film and web.', x, 1030, { ...o, size: 76, wd: 96, wg: .62 }, b, 54.2)
  const u = step(b, 54.6, 55.2, E.out); box(ctx, x, 1130, 880 * u, 6, '#4A4B55'); say(ctx, 'Drive it yourself:', x, 1240, { size: 76, wd: 96, wg: .62, color: C.milk }, b, 54.8); say(ctx, 'six-gears-showroom', x, 1346, { size: 104, wg: 1, wd: wide('six-gears-showroom', 880, 104), gap: .012, color: C.amber }, b, 55.0); say(ctx, '.vercel.app', x, 1452, { size: 104, wg: 1, wd: wide('six-gears-showroom', 880, 104), gap: .012, color: C.amber }, b, 55.25)
  const q = step(b, 55.4, 56); if (q) { ctx.globalAlpha = q; ['Unofficial fan project.', 'Not linked to Volkswagen.'].forEach((t, i) => text(ctx, t, x, 1546 + i * 56, { size: 46, wd: 92, wg: .55, color: '#C4C5CC' })); ctx.globalAlpha = 1 }
  // the ball rolls in as the full stop behind the name, and at the end it fills the picture
  const L = layout('Mathur', LAST), bx = x - 6 + L.width + 58, by = 912 - 40, r = step(b, 53.7, 54.7, E.out), hop = Math.abs(Math.sin(clamp((b - 53.7) / 1) * Math.PI * 1.5)) * 300 * (1 - r), grow = step(b, 59.25, 60, bez(.7, 0, .4, 1)); disc(ctx, lerp(1250, bx, r), by - hop, 40 * (b > 55 && b < 59.2 ? 1 + .22 * (1 - E.out(mod(b, 1) / .8)) * Math.min(1, mod(b, 1) * 15) : 1) + 1750 * grow, C.amber)
}
