// The line of the road around the car: where it goes from here, ahead and behind, so bends, crests and S-curves can be seen coming.
import { Vector4 } from 'three'; import { ROUTES } from './routes.js'
export const N = 41, FROM = -160, STEP = 20                                                     // one point every 20 metres, from 160 behind to 640 ahead
export const fresh = () => Array.from({ length: N }, (_, i) => new Vector4(FROM + i * STEP, 0, 0, 0))   // along, to the right, up, heading (to the right)
export const WAY = /* glsl */`
uniform vec4 uWay[${N}];
vec4 lineAt(float x) { float f = (x + ${(-FROM).toFixed(1)}) / ${STEP.toFixed(1)}, i = clamp(floor(f), 0., ${N - 2}.), t = f - i; vec4 a = uWay[int(i)], b = uWay[int(i) + 1];
  if (t < 0.) return a + vec4(cos(a.w), sin(a.w), 0., 0.) * t * ${STEP.toFixed(1)}; if (t > 1.) return b + vec4(cos(b.w), sin(b.w), 0., 0.) * (t - 1.) * ${STEP.toFixed(1)};
  float t2 = t * t, t3 = t2 * t, l = ${STEP.toFixed(1)}; vec2 p = a.xy * (2. * t3 - 3. * t2 + 1.) + b.xy * (3. * t2 - 2. * t3) + l * ((t3 - 2. * t2 + t) * vec2(cos(a.w), sin(a.w)) + (t3 - t2) * vec2(cos(b.w), sin(b.w))); return vec4(p, mix(a.z, b.z, t), mix(a.w, b.w, t)); }
`
export function winding(P, name, loop) { // half of 1 / radius at a place along the road, to the right is positive
  const R = ROUTES[name], turns = P.turns ?? [], ease = (t) => t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t)
  const curve = (s) => { let k = 0; if (R) { const f = ((s / 20) % R.length + R.length) % R.length, i = Math.floor(f), g = f - i; k = -(R[i] * (1 - g) + R[(i + 1) % R.length] * g) / 1e5 * (P.wind_ ?? 1) } else k = (Math.sin(s / P.bendAt) + .55 * Math.sin(s / P.bendAt * 2.3 + 1.7)) * .62 * P.bend
    if (turns.length) { const q = ((s % loop) + loop) % loop; for (const [a, b, v, soft = 30] of turns) { const on = ease((q - a) / soft) * ease((b - q) / soft); k = k * (1 - on) + v * on } } return k }
  const hill = (s) => Math.sin(s / ((P.bendAt ?? 200) * 1.6) + .8) * (P.hill ?? 0), d = 5, most = P.most ?? 1.3
  const fill = (W, s) => { for (const way of [1, -1]) { let x = 0, z = 0, y = 0, h = 0, up = 0; const i0 = -FROM / STEP; for (let i = i0, k = 0; i >= 0 && i < N; i += way) { const a = most * Math.tanh(h / most); W[i].set(x, z, y, a); for (let j = 0; j < STEP / d; j++, k++) { const m = s + way * (k + .5) * d; h += way * curve(m) * d; const c = most * Math.tanh(h / most); x += way * Math.cos(c) * d; z += way * Math.sin(c) * d; h += way * curve(m) * d; up += way * hill(m) * d; y += way * up * d; up += way * hill(m) * d } } } return W }
  return { curve, hill, fill }
}
