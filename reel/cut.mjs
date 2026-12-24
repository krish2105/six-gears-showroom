// node cut.mjs reel|story [first last step]     joins the filmed scenes into the 1080 x 1920 film: cuts, phone frame, captions -> frames/cut-<name>/0000.jpg. 30 pictures a second, every cut on a multiple of 15 so it sits on the beat of a 120 song
import { createServer } from 'node:http'; import { createRequire } from 'node:module'; import { join, extname, sep } from 'node:path'; import { mkdir, readFile, readdir, writeFile } from 'node:fs/promises'
const here = import.meta.dirname, { chromium } = createRequire(import.meta.url)('playwright-core'), [film = 'reel', a0, b0, step = 1] = process.argv.slice(2)
// [scene, how many pictures, how it is shown, words, extras]   *word* = amber.  from: first picture of the scene, rate: speed, shot: 'full' or 'phone'
export const FILMS = {
  reel: [
    ['hook', 45, 'full', 'This car is|*not a photo.*'],
    ['desk', 60, 'full', 'It is|*a website.*'],
    ['gears', 75, 'full', 'Scroll, and it|*changes gear.*', { from: 15 }],
    ['face', 30, 'full', '2022 face.|*2026 face.*'],
    ['doors', 30, 'full', '*Open* the doors.', { from: 4 }],
    ['cabin', 45, 'full', '*Sit* inside.', { from: 16 }],
    ['engine', 30, 'full', 'See *the engine.*', { from: 6 }],
    ['pick', 30, 'phone', 'Pick your *colour.*'],
    ['lanes', 90, 'phone', 'Take it for *a spin.*'],
    ['pink', 30, 'full', 'Pink City.', { from: 6, tag: 'Jaipur' }],
    ['sea', 30, 'full', 'Marine Drive.', { from: 6, tag: 'Mumbai' }],
    ['snow', 30, 'full', 'Ladakh.', { from: 6, tag: 'Snow mountains and all' }],
    ['dubai', 30, 'full', 'Dubai also.', { from: 6, tag: 'And 9 more roads' }],
    ['honk', 45, 'full', '*Horn OK* please!', { from: 2, rings: [10, 25] }],
    ['city', 30, 'full', 'Rain also *included.*', { from: 6 }],
    ['overhead', 15, 'full', '*Ten* cameras.', { from: 8 }],
    ['rim', 15, 'full', '', { from: 8, keep: true }],
    ['driver', 15, 'full', '', { from: 8, keep: true }],
    ['salt', 15, 'full', '', { from: 8, keep: true }],
    ['photo', 30, 'phone', 'Click *a photo.*'],
    ['prices', 30, 'phone', 'Compare *prices.*', { from: 6 }],
    ['circle', 45, 'full', 'Made by|*Krishna Mathur*', { from: 4 }],
    ['end', 105, 'full', 'Comment *DRIVE*|for the link', { site: 'six-gears-showroom.vercel.app', bio: 'Link in bio', small: 'Unofficial fan project. Not linked to Volkswagen.', size: 92, top: 236 }],
  ],
  story: [
    ['hook', 45, 'full', '#1|car in *real 3D*', { from: 3 }],
    ['pink', 15, 'full', '#13|roads', { from: 8, tag: 'Pink City, Jaipur' }],
    ['sea', 15, 'full', '', { from: 8, keep: true, tag: 'Marine Drive, Mumbai' }],
    ['snow', 15, 'full', '', { from: 8, keep: true, tag: 'Ladakh' }],
    ['dubai', 15, 'full', '', { from: 8, keep: true, tag: 'Dubai' }],
    ['overhead', 15, 'full', '#10|cameras', { from: 8 }],
    ['rim', 15, 'full', '', { from: 8, keep: true }],
    ['driver', 15, 'full', '', { from: 8, keep: true }],
    ['salt', 15, 'full', '', { from: 8, keep: true }],
    ['turn', 45, 'full', '#8|colours, and *your own*', { from: 10 }],
    ['lanes', 60, 'phone', '*0* apps to install', { from: 4 }],
    ['honk', 30, 'full', '#1|*loud* horn', { from: 6, rings: [4, 16] }],
    ['desk', 45, 'full', '#1|creator: *Krishna Mathur*'],
    ['end', 105, 'full', 'Drive it *yourself*', { arrow: true, site: 'six-gears-showroom.vercel.app', small: 'Unofficial fan project. Not linked to Volkswagen.', size: 112 }],
  ] }
const T = { '.html': 'text/html', '.jpg': 'image/jpeg', '.png': 'image/png', '.ttf': 'font/ttf', '.woff2': 'font/woff2' }, list = FILMS[film], total = list.reduce((s, q) => s + q[1], 0)
if (process.argv[1]?.endsWith('cut.mjs')) {
  const srv = createServer(async (q, r) => { const f = join(here, decodeURIComponent(new URL(q.url, 'http://x').pathname)); if (!f.startsWith(here + sep)) { r.statusCode = 403; return r.end() } if (q.url === '/stage') { r.setHeader('content-type', 'text/html'); return r.end(HTML) } try { const b = await readFile(f); r.setHeader('content-type', T[extname(f)] ?? 'application/octet-stream'); r.end(b) } catch { r.statusCode = 404; r.end() } })
  const HTML = `<!doctype html><meta charset=utf-8><style>
@font-face{font-family:Anybody;src:url(/page/fonts/anybody.ttf);font-weight:100 900;font-stretch:50% 150%}@font-face{font-family:Hanken;src:url(/page/fonts/hanken.woff2);font-weight:100 900}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#06080b;overflow:hidden;position:relative;color:#f5f7fa}img{display:block}
#full,#blur{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;will-change:transform}#blur{inset:-80px;width:1240px;height:2080px;filter:blur(38px) brightness(.42) saturate(1.2)}
#top{position:absolute;inset:0;background:linear-gradient(to bottom,rgb(6 8 12/.72),rgb(6 8 12/.56) 26%,transparent 44%)}
#phone{position:absolute;left:50%;top:436px;width:560px;height:1212px;margin-left:-280px;transform-origin:50% 60%;will-change:transform}#phone i{position:absolute;inset:-15px;border-radius:83px;background:linear-gradient(120deg,#6d7178,#1c1e22 18%,#0d0e10 50%,#24272b 82%,#80858d);box-shadow:0 60px 120px rgb(0 0 0/.65),0 0 0 2px rgb(255 255 255/.10)}#phone b{position:absolute;inset:-7px;border-radius:75px;background:#000}#phone u{position:absolute;inset:0;border-radius:68px;overflow:hidden}#phone img{width:560px;height:1212px}
#words{position:absolute;left:64px;right:64px;top:282px;font:850 92px/1.06 Anybody;font-stretch:112%;letter-spacing:-.012em;text-align:center}.line{display:block;white-space:nowrap;margin-left:auto;margin-right:auto;overflow:hidden;padding:.06em 0 .16em;margin-bottom:-.12em}.w{display:inline-block;will-change:transform;white-space:pre;text-shadow:0 4px 34px rgb(0 0 0/.55)}.hot{color:#ff8a2b}.num{font-size:3.1em;line-height:.86;padding-bottom:.03em;font-stretch:125%;color:#ff8a2b;margin-bottom:-.06em}
#site{position:absolute;left:50px;right:50px;text-align:center;font:800 58px/1.1 Hanken;letter-spacing:-.01em;text-shadow:0 2px 18px rgb(0 0 0/.9)}#bio{position:absolute;left:64px;right:64px;text-align:center;font:800 62px/1.2 Hanken;color:#ff8a2b;text-shadow:0 2px 18px rgb(0 0 0/.9)}
#credit{position:absolute;left:64px;right:64px;text-align:center;font:700 46px/1.2 Hanken;text-shadow:0 2px 18px rgb(0 0 0/.8)}#small{position:absolute;left:64px;right:64px;text-align:center;font:600 30px/1.3 Hanken;color:#dfe5ec;text-shadow:0 2px 12px #000}
#tag{position:absolute;left:64px;right:64px;top:408px;text-align:center;font:700 46px/1.2 Hanken;text-shadow:0 2px 18px rgb(0 0 0/.9)}
#rings{position:absolute;left:0;top:0;width:1080px;height:1920px}#arrow{position:absolute;left:50%;top:0;width:120px;margin-left:-60px}#flash{position:absolute;inset:0;background:#fff;opacity:0}</style>
<img id=blur><img id=full><div id=phone><i></i><b></b><u><img id=face></u></div><div id=top></div><svg id=rings viewBox="0 0 1080 1920" fill=none stroke="#fff"></svg><div id=words></div><div id=tag></div><div id=credit></div><div id=site></div><div id=bio></div><div id=small></div><svg id=arrow viewBox="0 0 120 150" fill=none stroke="#ff8a2b" stroke-width=15 stroke-linecap=round stroke-linejoin=round><path d="M60 14v112M18 86l42 42 42-42"/></svg><div id=flash></div>`
  await new Promise((r) => srv.listen(0, '127.0.0.1', r)); const out = join(here, 'frames', 'cut-' + film); await mkdir(out, { recursive: true }); const count = {}; for (const [k, , , , x] of list) { const s = x?.use ?? k; count[s] ??= (await readdir(join(here, 'frames/reel', s)).catch(() => [])).filter((f) => f.endsWith('.jpg')).length }
  const todo = []; for (let n = +(a0 ?? 0); n < +(b0 ?? total); n += +step) todo.push(n); const b = await chromium.launch({ channel: 'chrome', headless: true }), t0 = Date.now(); let bad = 0
  await Promise.all([1, 2, 3].map(async () => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', (e) => { bad++; console.log('PAGE', e.message) }); await p.goto(`http://127.0.0.1:${srv.address().port}/stage`); await p.evaluate(async ([list, count]) => { await Promise.all([document.fonts.load('850 90px Anybody'), document.fonts.load('700 40px Hanken')]); const $ = (s) => document.querySelector(s), out = (x) => 1 - (1 - Math.min(1, Math.max(0, x))) ** 4, S = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t) }; let shown = ''
      const load = async (e, src) => { if (e.dataset.s !== src) { e.dataset.s = src; e.src = src; await e.decode() } }
      window.draw = async (n) => { let k = 0, at = 0; while (n >= at + list[k][1]) at += list[k++][1]; const [scene, len, shot, text0, x = {}] = list[k], f = n - at, u = f / len; let text = text0, tf = k ? f : f + 5 /* the first words are there almost at once */, tl = len, h = k; if (x.keep) { while (list[h][4]?.keep) h--; let s = 0; for (let q = h; q < k; q++) s += list[q][1]; text = list[h][3]; tf = f + s } let e = h; tl = list[h][1]; while (list[e + 1]?.[4]?.keep) tl += list[++e][1]
        const set = x.use ?? scene, pic = Math.min(count[set] - 1, Math.floor((x.from ?? 0) + f * (x.rate ?? 1))), src = '/frames/reel/' + set + '/' + String(pic).padStart(4, '0') + '.jpg', phone = shot === 'phone'
        $('#phone').style.display = $('#blur').style.display = phone ? 'block' : 'none'; $('#full').style.display = phone ? 'none' : 'block'; const punch = k && !['end', 'link'].includes(scene) ? .075 * (1 - out(f / 11)) : 0
        if (phone) { await Promise.all([load($('#blur'), src), load($('#face'), src)]); const q = list[k - 1]?.[2] === 'phone' ? 1 : out(f / 15), z = 1 + .035 * u; $('#phone').style.transform = 'perspective(2600px) translateY(' + (1 - q) * 460 + 'px) rotateX(' + (1 - q) * 16 + 'deg) rotateY(' + (-7 + 12 * S(0, 1, u)) + 'deg) scale(' + z + ')' } else { await load($('#full'), src); $('#full').style.transform = 'scale(' + (1 + punch) + ')' }
        $('#flash').style.opacity = k && f < 3 ? .16 * (1 - f / 3) : 0
        if (shown !== h + text) { shown = h + text; $('#words').innerHTML = text ? text.split('|').map((l) => { let hot = false; if (l[0] === '#') return '<span class="line num" data-to="' + l.slice(1) + '"><span class=w>' + l.slice(1) + '</span></span>'; return '<span class=line>' + l.split(/(\*| )/).filter(Boolean).map((w) => { if (w === '*') { hot = !hot; return '' } return w === ' ' ? ' ' : '<span class="w' + (hot ? ' hot' : '') + '">' + w + '</span>' }).join('') + '</span>' }).join('') : ''; let z = list[h][4]?.size ?? 96; $('#words').style.fontSize = z + 'px'; for (const l of document.querySelectorAll('.line')) { l.style.width = 'max-content'; const w = l.classList.contains('num') ? 0 : l.offsetWidth; l.style.width = ''; if (w > 940) z = Math.min(z, (list[h][4]?.size ?? 96) * 940 / w) } $('#words').style.fontSize = z + 'px'; $('#words').style.top = (list[h][4]?.top ?? 282) + 'px' }
        for (const e of document.querySelectorAll('.num')) { const to = +e.dataset.to; e.firstChild.textContent = to < 3 ? to : Math.max(1, Math.round(to * out((tf - 1) / 16))) } const last = k === list.length - 1; [...document.querySelectorAll('.w')].forEach((w, i) => { const y = 1 - out((tf - 2 - i * 2.2) / 12), o = last ? 0 : S(tl - 5, tl, h ? tf : f); w.style.transform = 'translateY(' + (y * 118 - o * 118) + '%)' })
        $('#tag').textContent = x.tag ?? ''; $('#tag').style.top = $('#words').offsetTop + $('#words').offsetHeight + 4 + 'px'; $('#tag').style.opacity = x.tag ? S(h === k ? 6 : 0, h === k ? 14 : 5, f) * (1 - S(len - 3, len, f)) : 0
        const c = x.site && f > 8, low = $('#words').offsetTop + $('#words').offsetHeight; for (const [e, t, y, a] of [['#site', x.site, low + 14, 8], ['#bio', x.bio, 1376, 14], ['#small', x.small, x.bio ? 1462 : low + 98, 18]]) { $(e).textContent = c && t ? t : ''; $(e).style.top = y + 'px'; $(e).style.opacity = S(a, a + 10, f) } // above and below the laptop: its screen stays free
        $('#arrow').style.display = x.arrow && f > 22 ? 'block' : 'none'; $('#arrow').style.top = 1306 + 16 * Math.sin(f / 30 * Math.PI * 2 * 1.1) + 'px'; $('#arrow').style.opacity = S(22, 32, f)
        $('#rings').innerHTML = (x.rings ?? []).flatMap((r) => [0, 5, 10].map((d) => { const t = (f - r - d) / 20; return t > 0 && t < 1 ? '<circle cx=540 cy=1010 r=' + (150 + 560 * out(t)) + ' stroke-width=' + (12 * (1 - t) + 2) + ' opacity=' + .75 * (1 - t) + ' />' : '' })).join('') } }, [list, count])
    while (todo.length) { const n = todo.shift(); try { await p.evaluate((n) => draw(n), n) } catch (e) { bad++; console.log('MISSING', n, String(e).slice(0, 160)); continue } await writeFile(join(out, String(n).padStart(4, '0') + '.jpg'), await p.screenshot({ type: 'jpeg', quality: 96 })) } }))
  console.log(film, total, 'pictures =', (total / 30).toFixed(1), 's; done in', ((Date.now() - t0) / 1000).toFixed(0), 's, problems:', bad); await b.close(); srv.close()
}
