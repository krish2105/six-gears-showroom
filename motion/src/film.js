import { BEAT, W, H, clamp, step, bez } from './kit.js'
import * as S from './scenes.js'
// [first beat, scene, how it comes in]: 'up' and 'down' push like the lever moves, a function draws its own way in
export const CUTS = [[0, S.hook], [4, S.gateway, S.intoBall], [6, S.paints, S.outOfBall], [15, S.size, 'down'], [21, S.engine, 'up'], [27, S.parts, 'down'], [35, S.roads, 'up'], [43, S.website, 'down'], [50, S.back, 'up'], [53, S.name, S.dark]]
const IO = bez(.72, 0, .12, 1)
export function draw(ctx, t) {
  const b = Math.max(0, t / BEAT); let i = 0; while (i + 1 < CUTS.length && b >= CUTS[i + 1][0] - (typeof CUTS[i + 1][2] === 'string' ? .38 : 0)) i++
  const [at, scene, way] = CUTS[i], one = (s, dy, y0, y1) => { ctx.save(); ctx.beginPath(); ctx.rect(0, y0, W, y1 - y0); ctx.clip(); ctx.save(); ctx.translate(0, dy); s(ctx, b); ctx.restore(); S.chapter(ctx, b, s); ctx.restore() }
  ctx.save()
  if (typeof way === 'string' && b < at + .5) { const p = step(b, at - .38, at + .5, IO), d = way === 'up' ? -1 : 1, y = way === 'up' ? H * (1 - p) : H * p; if (d < 0) { one(CUTS[i - 1][1], -H * p, 0, y); one(scene, H * (1 - p), y, H) } else { one(scene, H * (p - 1), 0, y); one(CUTS[i - 1][1], H * p, y, H) } }
  else if (typeof way === 'function' && b < at + 1.1) way(ctx, b, () => one(CUTS[i - 1][1], 0, 0, H), () => one(scene, 0, 0, H))
  else one(scene, 0, 0, H)
  ctx.restore()
}
