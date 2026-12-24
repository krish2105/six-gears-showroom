// The ready-made pictures of the car that stand there while the live one is on its way: the first view, seen by the site's own engine.
// node still.mjs FOLDER   (needs the site on localhost:5320)   then: webp versions go to reel/page/still-wide.webp and still-tall.webp
import { chromium } from 'playwright-core'; import { writeFileSync } from 'node:fs'
const out = process.argv[2] ?? '.', b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 2200, height: 900 } })
await p.addInitScript(() => { window.FULL = true }); await p.goto(process.env.URL ?? 'http://localhost:5320/#around'); await p.evaluate(() => document.querySelector('#around').scrollIntoView()); await p.waitForFunction(() => window.car, null, { timeout: 60000 }); await p.waitForTimeout(1500)
for (const [name, w, h, far, half] of [['wide', 2160, 1210, 1, 1.4], ['tall', 1000, 3200, 1.16, 3.2]]) { // half: how much taller than the screen (wide), or than it is wide (tall)
  const url = await p.evaluate(async ([w, h, far, half]) => { const { cam, host } = window.car, to = host.ctl.target, V = cam.position.constructor; cam.position.copy(new V(6.15, 1.22, 5.5)).sub(to).multiplyScalar(far).add(to); cam.lookAt(to); cam.fov = 2 * Math.atan(Math.tan(13 * Math.PI / 180) * half) * 180 / Math.PI; const f = await window.car.photo(w, h, [w, h], ''); return new Promise((r) => { const q = new FileReader(); q.onload = () => r(q.result); q.readAsDataURL(f) }) }, [w, h, far, half])
  writeFileSync(`${out}/still-${name}.png`, Buffer.from(url.split(',')[1], 'base64'))
}
await b.close()
