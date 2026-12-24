// One function draws everything from (set, frame). Scrolling, clicking and the reel all call it, so they always agree.
const N = { hero: 240, tunnel: 480, road: 240, show: 300 }, LEN = 40, $ = (s) => document.querySelector(s), reel = new URLSearchParams(location.search).has('reel')
const ext = new URLSearchParams(location.search).get('ext') ?? 'webp', calm = matchMedia('(prefers-reduced-motion: reduce)').matches && !reel
const cl = (x) => Math.min(1, Math.max(0, x)), mix = (a, b, t) => a + (b - a) * t, S = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t) }, out = (a, b, x) => 1 - (1 - cl((x - a) / (b - a))) ** 3
const GEARS = [
  ['Candy White', 'Shows you every line.', [['4,561 mm', 'long'], ['1,752 mm', 'wide'], ['1,507 mm', 'high'], ['2,651 mm', 'wheelbase']]],
  ['Reflex Silver', 'Borrows its colour from the sky.', [['999 cc', 'turbo petrol'], ['3', 'cylinders'], ['115 PS', 'power'], ['178 Nm', 'torque']]],
  ['Carbon Steel Grey', 'Quiet, until the light moves.', [['521 L', 'boot'], ['1,050 L', 'seats folded'], ['179 mm', 'off the ground'], ['5', 'seats']]],
  ['Deep Black Pearl', 'Mostly reflections.', [['5 stars', 'Global NCAP, 2023'], ['6', 'airbags'], ['29.71 / 34', 'adult safety'], ['42 / 49', 'child safety']]],
  ['Wild Cherry Red', 'Dark, until the sun finds it.', [['6 gears', 'manual'], ['6 gears', 'automatic'], ['16 in', 'Razor wheels'], ['205/55', 'tyres']]],
  ['Lava Blue', 'Scroll. We are taking this one.', [['₹15.16 lakh', 'manual'], ['₹16.35 lakh', 'automatic'], ['LED', 'lamps, front and rear'], ['1', 'sunroof']]]]
const CH = [ // first frame, last frame, heading, line under it, place on the page
  [4, 62, 'Low nose, long roof.', 'Virtus Topline in Lava Blue. 4,561 mm from end to end.', 'l'], [78, 118, 'Two bright lines, lamp to lamp.', 'Chrome above, chrome below, black in between.', 'b'], [136, 180, 'Light with a corner in it.', 'Full LED headlamps. The white line is the daytime light.', 'bl'], [200, 242, '2,651 mm between the wheels.', 'Most of it is room for people.', 'c'],
  [262, 296, 'Razor. Sixteen inches.', 'Machined faces, black pockets.', 'r'], [320, 358, 'Three cylinders, 178 Nm.', '1.0 TSI turbo petrol. 115 PS.', 'l'], [374, 410, 'Dark glass, red light.', 'LED tail lamps, and 521 litres behind that lid.', 'b'], [430, 476, 'Off you go.', '', 'l']]
const RD = [[22, 66, 'Take the long way.', '', 'l'], [84, 142, 'Everyone else is already parked.', '', 'tl'], [176, 214, 'You have arrived.', '', 't']]
const PLACE = { l: ['left:var(--pad);bottom:12%', 0], bl: ['left:var(--pad);bottom:7%', 0], b: ['left:var(--pad);bottom:7%', 0], r: ['right:var(--pad);top:17%', 1], c: ['left:var(--pad);top:14%', 0], tl: ['left:var(--pad);bottom:9%', 0], t: ['left:var(--pad);bottom:9%', 0] }
const SPECS = [['Car', 'Virtus Topline'], ['Engine', '1.0 TSI petrol, 3 cylinders'], ['Power', '115 PS'], ['Torque', '178 Nm'], ['Gearbox', '6-speed manual or automatic'], ['Boot', '521 L'], ['Crash test', '5 stars, Global NCAP 2023'], ['Price', 'from ₹15.16 lakh']]
const GATE = [[34, 31], [34, 91], [84, 31], [84, 91], [134, 31], [134, 91]], LAB = await (await fetch('labels.json')).json()

// ---- pictures: the film comes as video (film.js); separate pictures only for old browsers and for recording the reel
import { openFilm } from './film.js'
const img = {}, src = (s, f) => `${reel ? 'f' : 'fs'}/${s}/${String(f).padStart(4, '0')}.${ext}${reel ? '' : '?v=2'}`
function get(s, f) { const k = s + f; if (!img[k]) { const i = img[k] = new Image(); i.decoding = 'async'; i.src = src(s, f); i.onload = () => { i.ok = true; dirty = true; if (film) film.news = true } } return img[k] }
const cv = $('#c'), g = cv.getContext('2d', { alpha: false }), view = { w: 1, h: 1 }, box = { x: 0, y: 0, w: 1, h: 1 }, tiny = document.createElement('canvas'), soft = document.createElement('canvas'), tg = tiny.getContext('2d', { alpha: false }), sg = soft.getContext('2d'); tiny.width = 24; tiny.height = 14
let W, H, dirty = true, mask = null, film = null
function size() { // the height without the phone's address bar, so nothing moves when that bar slides away
  const w = innerWidth, h = reel ? innerHeight : $('#lvh').offsetHeight || innerHeight, d = reel ? window.DENSE ?? 1 : w < h * .8 ? Math.min(2, devicePixelRatio) : Math.min(devicePixelRatio, Math.max(1, 1760 / w)); view.w = w; view.h = h
  const nw = Math.round(w * d), nh = Math.round(h * d); if (nw === W && nh === H) return; W = cv.width = nw; H = cv.height = nh; g.imageSmoothingQuality = 'medium'; tg.imageSmoothingQuality = 'medium'; mask = null; dirty = true
} addEventListener('resize', size); size()
function draw(list, s, f, small) { // list: one picture, or two with how much of the second
  const i = list[0][0], up = W < H * .8, z = { hero: 1.42, tunnel: 1.7, road: 1.7, show: mix(1.1, 1.5, S(122, 190, f)) }[s], r = up ? W / 1280 * z : Math.max(W / 1280, H / 720), w = 1280 * r, h = 720 * r, x = (W - w) * (up && s === 'show' ? mix(.5, .16, S(122, 190, f)) : .5), y = up ? H * .37 - h / 2 : (H - h) / 2, d = W / view.w; Object.assign(box, { x: x / d, y: y / d, w: w / d, h: h / d })
  if (up) { // an upright phone: the picture sits in the upper part and melts into its own colours
    tg.drawImage(small ?? i, 0, 0, 24, 14); g.drawImage(tiny, -W * .3, -H * .1, W * 1.6, H * 1.2); g.fillStyle = 'rgb(8 10 14 / .5)'; g.fillRect(0, 0, W, H); const hh = Math.round(h); if (soft.width !== W || soft.height < hh) { soft.width = W; soft.height = Math.ceil(hh * 1.02); mask = null }
    if (mask?.h !== hh) { mask = { h: hh, g: sg.createLinearGradient(0, 0, 0, hh) }; for (const [a, c] of [[0, 'transparent'], [.16, '#000'], [.86, '#000'], [1, 'transparent']]) mask.g.addColorStop(a, c) }
    sg.globalCompositeOperation = 'copy'; for (const [p, a] of list) { sg.globalAlpha = a; sg.drawImage(p, x, 0, w, h); sg.globalCompositeOperation = 'source-over' } sg.globalAlpha = 1; sg.globalCompositeOperation = 'destination-in'; sg.fillStyle = mask.g; sg.fillRect(0, 0, W, soft.height); g.drawImage(soft, 0, 0, W, hh, 0, y, W, hh)
  } else { for (const [p, a] of list) { g.globalAlpha = a; g.drawImage(p, x, y, w, h) } g.globalAlpha = 1 }
}
let rest = 0, lastAt = 0, lastKey = '', spare = null                                                          // rest: 1 once scrolling has stopped, then one sharp picture, no blend
const FROM = { hero: 0, tunnel: 240, road: 720, show: 960 }
function oldPictures() { // for browsers that cannot unpack video themselves: every fourth picture (every second in the opening, which plays by itself), near ones first
  const name = (i) => { const s = i >= 960 ? 'show' : i >= 720 ? 'road' : i >= 240 ? 'tunnel' : 'hero'; return [s, i - FROM[s]] }, pic = (i) => { const [s, f] = name(i); return img[s + f]?.ok ? img[s + f] : null }, q = []; for (const w of [16, 8, 4]) for (let i = 0; i < 1260; i += w) if (!q.includes(i)) q.push(i)
  const more = () => { if (window.carFirst?.()) return setTimeout(more, 250); const i = q.shift(); if (i === undefined) return; const p = get(...name(i)); p.ok ? more() : (p.addEventListener('load', more), p.addEventListener('error', more)) }
  return { news: true, start() { for (let k = 0; k < LEN; k += 2) get('hero', k); for (let k = 0; k < 6; k++) more() }, ready: () => !!pic(LEN - 2), want(i, d) { if (i < LEN) get('hero', i & ~1); for (let k = 0; k < 24; k += 4) { const j = (i & ~3) + k * (d < 0 ? -1 : 1); if (j >= 0 && j < 1260) get(...name(j)) } }, get(i) { for (let k = 0; k < 40; k++) for (const j of [i - k, i + k]) if (j >= 0 && j < 1260 && pic(j)) return [pic(j), j, 'old']; return null }, exact: () => null, rest() {} }
}
function picture(s, f, dim = 0) {
  const glow = s === 'road' ? S(226, 239, f) ** 1.6 : s === 'show' ? (1 - S(0, 15, f)) ** 1.4 : 0
  if (reel) { const i = get(s, f); if (i.ok) draw([[i, 1]], s, f) } else {
    const at = FROM[s] + f, a = Math.floor(at + 1e-4), v = at - lastAt; lastAt = at; film.want(a, Math.abs(v) > .01 ? v : 0, 0, 1259)
    let p = film.get(a); if (film.sick && !spare) { spare = oldPictures(); spare.start() } if (spare) { spare.want(a, v); const q = spare.get(a); if (q && (!p || Math.abs(q[1] - a) < Math.abs(p[1] - a))) p = q } if (!p) return; const end = FROM[s] + N[s] - 1; let t = at - a; t += (Math.round(t) - t) * rest; const b = Math.abs(v) < 1.2 && t > .03 && a < end && p[1] === a ? film.exact(a + 1, p[2]) : null, key = [p[1], p[2], b ? t.toFixed(2) : 0, dim.toFixed(3), glow.toFixed(3), s === 'show' ? f.toFixed(1) : s].join(); window.shown = { i: p[1], want: a, kind: p[2], here: film.tracks?.lo.has(a) }
    if (key === lastKey && !dirty) return; lastKey = key; dirty = false; draw(b ? [[p[0], 1], [b, t]] : [[p[0], 1]], s, f, film.exact(p[1], 'lo'))
  }
  if (dim) { g.fillStyle = `rgb(6 8 12 / ${dim})`; g.fillRect(0, 0, W, H) } if (glow > .004) { g.fillStyle = `rgb(255 232 205 / ${glow})`; g.fillRect(0, 0, W, H) } // through the lit doorway
}

// ---- words, dial, labels
const show = (el, o) => { el.style.opacity = o; el.style.visibility = o < .01 ? 'hidden' : 'visible' }, set = (el, t) => { if (el._t !== t) { el._t = t; el.innerHTML = t } }, words = (t) => t.split(' ').map((w) => `<span style="display:inline-block">${w}</span>`).join(' ')
function reveal(el, a, x = 0) { [...el.querySelectorAll('span')].forEach((s, i) => { const t = out(i * .07, .55 + i * .07, a); s.style.opacity = t * (1 - x); s.style.transform = `translateY(${(1 - t) * .55 - x * .3}em)` }) }
const polar = (r, a) => [100 + r * Math.sin(a * Math.PI / 180), 100 - r * Math.cos(a * Math.PI / 180)], arc = (r, a, b) => { const p = polar(r, a), q = polar(r, b); return `M${p}A${r} ${r} 0 ${b - a > 180 ? 1 : 0} 1 ${q}` }
$('#track').setAttribute('d', arc(92, -120, 120)); $('#ticks').innerHTML = Array.from({ length: 19 }, (_, i) => { const a = -120 + i * 240 / 18, p = polar(i % 3 ? 80 : 76, a), q = polar(84, a), n = polar(61, a); return `<path d="M${p}L${q}"/>` + (i % 3 ? '' : `<text x="${n[0]}" y="${n[1]}">${i * 10}</text>`) }).join('')
const speed = (s, f) => s === 'tunnel' ? 18 + 14 * S(0, 400, f) + 92 * S(425, 479, f) : Math.max(0, 124 - 34 * S(0, 40, f)) * (1 - S(78, 183, f))
function dial(s, f) { const p = (s === 'tunnel' ? f : 480 + f) / 719, v = speed(s, f); $('#fill').setAttribute('d', arc(92, -120, -120 + 240 * Math.max(.004, p))); $('#needle').setAttribute('transform', `rotate(${-120 + v / 180 * 240} 100 100)`); set($('#kmh'), String(Math.round(v))) }
$('#labels').innerHTML = LAB.gears.map((k, i) => `<button data-i="${i}" style="--l:${[2.2, 2.2, 1.6, 1.6, 6.6, 6.6][i]}em"><i><b>${GEARS[k][0]}</b><span>from ₹15.16 lakh</span></i></button>`).join(''); $('#rows').innerHTML = SPECS.map(([a, b]) => `<tr><th scope="row">${a}</th><td>${b}</td></tr>`).join('')
let gearShown = -1
function hero(gear, n, prev) {
  const t = n / 30, [name, line, facts] = GEARS[gear]; if (gearShown !== gear) { gearShown = gear; $('#name').innerHTML = words(name); $('#line').innerHTML = words(line); $('#facts').innerHTML = facts.map(([v, k]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join(''); document.querySelectorAll('.gate button').forEach((b, i) => b.setAttribute('aria-pressed', i === gear)) }
  reveal($('#name'), (t - .30) * 1.5); reveal($('#line'), (t - .45) * 1.6); [...$('#facts').children].forEach((d, i) => { const q = out(.42 + i * .06, .85 + i * .06, t); d.style.opacity = q; d.style.transform = `translateX(${(1 - q) * 1.4}em)` })
  const a = GATE[prev ?? gear], b = GATE[gear], u = S(0, .30, t) * 3, k = $('#knob'), same = a[0] === b[0], x = same ? a[0] : mix(a[0], b[0], cl(u - 1)), y = same ? mix(a[1], b[1], S(0, 3, u)) : u < 1 ? mix(a[1], 61, u) : u < 2 ? 61 : mix(61, b[1], u - 2); k.setAttribute('cx', x); k.setAttribute('cy', y)
}
function chapter(list, f) {
  const c = list.find(([a, b]) => f >= a - 2 && f <= b + 12), el = $('#ch'); if (!c) return show(el, 0); const [a, b, h, p, pl] = c
  if (el._c !== c) { el._c = c; el.style.cssText = PLACE[pl][0] + ';text-align:' + (PLACE[pl][1] ? 'right' : 'left'); el.querySelector('h2').innerHTML = words(h); el.querySelector('p').innerHTML = p ? words(p) : ''; el.querySelector('p').style.marginLeft = PLACE[pl][1] ? 'auto' : 0 }
  show(el, 1); const x = S(b, b + 10, f); el.style.setProperty('--o', S(a - 2, a + 14, f) * (1 - x)); reveal(el.querySelector('h2'), (f - a) / 24, x); reveal(el.querySelector('p'), (f - a - 6) / 24, x)
}
function room(f, chosen) {
  const at = LAB.at[Math.min(f, 299)], a = S(54, 78, f) * (1 - S(146, 160, f)); show($('#pick'), S(50, 68, f) * (1 - S(140, 154, f))); $('#pick').style.transform = `translateY(${(1 - out(50, 74, f)) * .5}em)`
  document.querySelectorAll('#labels button').forEach((b, i) => { const [x, y, z] = at[i], q = out(56 + i * 4, 76 + i * 4, f) * a; show(b, z > 0 ? q : 0); b.style.left = Math.min(view.w * .905, Math.max(view.w * .095, box.x + x * box.w)) + 'px'; b.style.top = box.y + (y - .015) * box.h + 'px'; b.style.pointerEvents = q > .5 ? 'auto' : 'none' })
  const s = $('#sheet'), o = S(196, 214, f); show(s, o); set($('#sname'), GEARS[4][0]); [...document.querySelectorAll('#sheet h3, #rows tr, #back, #sheet .small')].forEach((r, i) => { const q = out(196 + i * 3, 214 + i * 3, f); r.style.opacity = q; r.style.transform = `translateX(${(1 - q) * 1.6}em)` })
}
export function paint(s, f, o = {}) {
  f = Math.min(N[s] - 1, Math.max(0, f)); if (reel || s === 'hero') f = Math.round(f); try { picture(s, f, o.dim ?? 0) } catch (e) { if (reel) throw e } /* the words and the scrolling go on, whatever the picture does */ f = Math.round(f); show($('#hero'), s === 'hero' ? 1 - (o.leave ?? 0) : 0); show($('#drive'), s === 'tunnel' || s === 'road' ? 1 : 0); show($('#room'), s === 'show' ? 1 : 0); $('#hero').style.pointerEvents = 'none'
  if (s === 'hero') hero(Math.floor(f / LEN), f % LEN, o.prev ?? Math.max(0, Math.floor(f / LEN) - 1)); if (s === 'tunnel') { chapter(CH, f); dial(s, f); show($('#dial'), S(0, 14, f)) } if (s === 'road') { chapter(RD, f); dial(s, f); show($('#dial'), 1 - S(196, 214, f)) } if (s === 'show') room(f)
}

if (reel) { document.documentElement.classList.add('reel') // the film asks for one frame at a time and waits until its picture is there
  $('#load').hidden = true; await document.fonts.ready; await Promise.all([document.fonts.load('800 40px Anybody'), document.fonts.load('500 20px Hanken')])
  window.frame = async (n) => {
    let s = 'hero', f = n; for (const k of ['hero', 'tunnel', 'road', 'show']) { s = k; if (f < N[k]) break; f -= N[k] } const i = get(s, f); if (!i.ok) await new Promise((r, j) => { i.addEventListener('load', r); i.addEventListener('error', () => j(s + f)) }); i.ok = true; await i.decode?.().catch(() => {})
    paint(s, f); const c = $('#cursor'), [x, y, press] = window.pointer?.(n, s, f) ?? [-9, -9, 0]; c.hidden = x < 0; c.style.transform = `translate(${x * innerWidth}px,${y * innerHeight}px) scale(${1 - .16 * press})`; for (const k in img) if (img[k] !== i) delete img[k]; return s + f
  }
  window.ready = true
} else { // ---- for people: scrolling drives everything; the gears can also be clicked or chosen by key
  $('#skip').onclick = () => $('#around').scrollIntoView({ behavior: 'instant' }); const VH = window.VHS = { hero: 2.5, tunnel: 4.4, road: 2.2, show: 2 }, total = VH.hero + VH.tunnel + VH.road + VH.show; $('#track-h').style.height = `${(total + 1) * 100}vh`
  // the six colours are one long film: each gear is 40 pictures and rests on its last one. Scrolling (or a click, or a key) chooses the gear, and the film runs there, forwards or backwards
  const FIRST = .12, STEP = .3, inGear = (y) => y < FIRST ? 0 : Math.min(5, 1 + Math.floor((y - FIRST) / STEP)), spot = (k) => k ? FIRST + (k - .5) * STEP : 0
  let gear = 0, reelAt = 0, opening = true, pos = 0, vel = 0, far = false, open = 0, want = 0; const shift = (k) => { gear = Math.min(5, Math.max(0, k)); pos = spot(gear); vel = 0; scrollTo({ top: pos * view.h, behavior: 'instant' }); dirty = true }
  document.querySelectorAll('.gate button').forEach((b) => b.onclick = () => shift(+b.dataset.g)); $('#labels').onclick = (e) => { const b = e.target.closest('button'); if (!b) return; const k = LAB.gears[+b.dataset.i]; if (k === 4) { want = 1; const end = (total - .55) * view.h; if (scrollY < end) scrollTo({ top: end, behavior: 'instant' }) /* tapped on the way in: go to where the red car can roll forward */ } else { reelAt = k * LEN; shift(k) } }; $('#back').onclick = () => { want = 0 }
  addEventListener('keydown', (e) => { if (scrollY < view.h * (VH.hero - .7)) { if (e.key >= '1' && e.key <= '6') shift(+e.key - 1); if (e.key === 'ArrowRight') shift(gear + 1); if (e.key === 'ArrowLeft') shift(gear - 1) } if (e.key === 'Escape') want = 0 })
  film = await openFilm().catch(() => null) ?? oldPictures(); film.start(0); const t1 = performance.now(), stiff = matchMedia('(pointer: coarse)').matches ? 40 : 24; let up = false; const skip = $('#skip'), hint = $('#pull')
  let was = performance.now(); (function tick(now) {
    requestAnimationFrame(tick); const dt = Math.min(.05, Math.max(0, now - was) / 1000); was = now
    if (!up) { if (!film.ready(0) && !(now - t1 > 900 && film.get(0))) { film.want(0, 1, 0, LEN - 1); return } up = true; $('#load').hidden = true; if (location.hash.length > 1 && scrollY < 9) document.getElementById(location.hash.slice(1))?.scrollIntoView({ behavior: 'instant' }) } // a link straight to the 3D car or the table lands there
    const goal = scrollY / view.h; if (Math.abs(goal - pos) > 3) { pos = goal - Math.sign(goal - pos) * .5; vel = 0 } // a far jump does not play the whole film
    if (calm) pos = goal; else { const e = pos - goal, k = (vel + stiff * e) * dt, x = Math.exp(-stiff * dt); pos = goal + (e + k) * x; vel = (vel - stiff * k) * x } // a soft spring: every flick of the wheel or finger flows into the next
    if (Math.abs(goal - pos) < 4e-4 && Math.abs(vel) < 4e-3) { pos = goal; vel = 0 } const r0 = rest; rest = pos === goal && !(open > 0 && open < 1) ? Math.min(1, rest + dt * 6) : 0; if (r0 !== rest) dirty = true
    const past = goal > total - VH.show + .35; if (past !== skip.past) { skip.past = past; skip.classList.toggle('off', past) } if (pos > total + 1.05) { if (!far) { far = true; film.rest() } return /* the live car and the table cover everything: give the memory back */ } far = false; hint.classList.toggle('off', goal > FIRST)
    if (pos < VH.hero) { gear = inGear(goal); const end = gear * LEN + LEN - 1, d = end - reelAt, far = Math.abs(d); if (gear) opening = false; reelAt = calm ? end : reelAt + Math.sign(d) * Math.min(far, dt * (opening ? 30 : far < 46 ? 60 : far < 91 ? 120 : 180)); /* whole pictures for every screen update, so it never judders */ const f = Math.round(reelAt), H = VH.hero; paint('hero', f, { prev: Math.max(0, Math.floor(f / LEN) - 1), leave: S(H - .75, H - .35, pos), dim: S(H - .62, H, pos) }); $('#hero').style.pointerEvents = pos < H - .6 ? 'auto' : 'none' }
    else { reelAt = 6 * LEN - 1; let p = pos - VH.hero; if (p < VH.tunnel) paint('tunnel', p / VH.tunnel * 479, { dim: 1 - S(0, .35, p) }); else if ((p -= VH.tunnel) < VH.road) paint('road', p / VH.road * 239); else { p -= VH.road; const a = cl(p / (VH.show - .6)) * 122; if (goal < total - .62) want = 0; if (a > 121 || want < open) open += Math.sign(want - open) * Math.min(Math.abs(want - open), dt / 3.2); paint('show', open > 0 ? 122 + open * 150 : a) } }
  })(was)
}
