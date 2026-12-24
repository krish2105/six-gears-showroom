// Where the eye can go: around the car, into both rows of seats, over the engine, into the boot. The way there is flown, not cut.
import { MathUtils, Vector3 } from 'three'
export const HOME = new Vector3(6.15, 1.22, 5.5) // where people stand when they look at a car: low, so the body stands against the sky
export const NEARER = 1.16, upright = (w, t) => 2 * Math.atan(Math.tan(w * Math.PI / 360) * t / Math.min(NEARER, t)) * 180 / Math.PI   // a phone held upright: hardly further away, a wider lens instead, so the eye stays inside the room
const V = (x, y, z) => new Vector3(x, y, z), NEAR = .05                                    // inside, the eye turns on the spot: the point looked at is 5 cm away
export const VIEWS = { // eye, point looked at, where to stand before getting in, which part must be open
  outside: { look: V(0, .50, 0) },
  driver: { eye: V(-.290, 1.226, .365), look: V(1.10, .985, .272), door: V(-.10, 1.36, 2.55), via: 'DoorFR', inside: true, wide: 60 },
  rear: { eye: V(-1.08, 1.17, .02), look: V(.62, .93, .02), door: V(-1.05, 1.36, 2.55), via: 'DoorRR', inside: true, wide: 62 },
  engine: { eye: V(3.06, 2.08, 1.06), look: V(1.36, .80, 0), keep: 'Bonnet', wide: 42 },
  boot: { eye: V(-4.42, 1.72, 1.24), look: V(-1.86, .80, 0), keep: 'Boot', wide: 40 }
}
export function pilot(cam, ctl, { calm, open, touched }) {
  let trip = null, name = 'outside', back = null; const look = VIEWS.outside.look.clone(), tmp = V(0, 0, 0)
  const polar = (p) => { const o = p.clone().sub(VIEWS.outside.look), d = o.length(); return [Math.atan2(o.x, o.z), Math.asin(o.y / d), d] }, from = ([a, e, d]) => V(Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e)).multiplyScalar(d).add(VIEWS.outside.look)
  const round = (a, b) => { const A = polar(a), B = polar(b); while (B[0] - A[0] > Math.PI) B[0] -= 2 * Math.PI; while (A[0] - B[0] > Math.PI) B[0] += 2 * Math.PI; const n = 24; return Array.from({ length: n + 1 }, (_, i) => { const k = i / n, d = A[2] + (B[2] - A[2]) * k; return from([A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k, d]) }) } // around the car, never through it
  const tall = () => Math.min(NEARER, Math.max(1, .92 / cam.aspect)), lens = (v) => { const w = v.wide ?? 26; return v.inside ? Math.min(84, w * Math.max(1, Math.min(1.42, 1.15 / cam.aspect))) : upright(w, Math.max(1, (v.keep ? .92 : 1.16) / cam.aspect)) }
  const settle = (v) => { // hand the eye back to the finger or mouse
    ctl.enabled = true; ctl.minDistance = 0; ctl.maxDistance = 99; if (v.inside) { ctl.target.copy(cam.position).add(tmp.copy(look).sub(cam.position).setLength(NEAR)); Object.assign(ctl, { rotateSpeed: -.34, minDistance: NEAR, maxDistance: NEAR, minPolarAngle: .95, maxPolarAngle: 2.25 }) }
    else { ctl.target.copy(look); const d = cam.position.distanceTo(look); Object.assign(ctl, { rotateSpeed: .7, minPolarAngle: .35, maxPolarAngle: v.keep ? 1.35 : 1.53, minDistance: v.keep ? Math.min(d, 1.5) : Math.min(d, 3.2), maxDistance: v.keep ? Math.max(d, 4.2) : Math.max(d, 9.5) }) }
    cam.near = v.inside ? .03 : .1; cam.updateProjectionMatrix() }
  const api = {
    get name() { return name }, get busy() { return !!trip }, get inside() { return !!VIEWS[name].inside }, look, lens,
    go(to) { if (to === name && !trip) return; const a = VIEWS[name], b = VIEWS[to], p0 = cam.position.clone(); if (name === 'outside' && !trip) back = p0.clone(); const eye = to === 'outside' ? back ?? HOME.clone() : b.inside ? b.eye.clone() : b.eye.clone().sub(b.look).multiplyScalar(tall()).add(b.look)
      if (!trip) { if (a.inside) look.copy(ctl.target).sub(p0).setLength(1.4).add(p0); else look.copy(ctl.target) } for (const k of ['engine', 'boot']) if (VIEWS[k].keep && k !== to && k === name) open(VIEWS[k].keep, false); if (b.keep) open(b.keep, true); if (b.via) open(b.via, true); if (a.via && !b.inside) open(a.via, true)
      let P = a.inside && b.inside ? [p0, V(-.62, 1.20, 0), eye] : a.inside ? [p0, a.door.clone(), ...round(a.door, eye).slice(1)] : b.inside ? [...round(p0, b.door), eye] : round(p0, eye)
      const L = [0]; for (let i = 1; i < P.length; i++) L.push(L[i - 1] + P[i].distanceTo(P[i - 1])); const len = L.at(-1); name = to; touched(); ctl.enabled = false; cam.near = b.inside || a.inside ? .03 : .1
      trip = { P, L, len, t: 0, T: calm ? .01 : MathUtils.clamp(.9 + len * .28, 1.3, 3.4), aim: b.look.clone(), look0: look.clone(), fov: cam.fov, to: lens(b), a, b, wait: a.inside && !b.inside && !calm ? .45 : 0 } },
    step(dt) { if (!trip) return false; const q = trip; if (q.wait > 0) { q.wait -= dt; return true } q.t = Math.min(1, q.t + dt / q.T); const e = q.t * q.t * q.t * (q.t * (q.t * 6 - 15) + 10), s = e * q.len; let i = 1; while (i < q.L.length - 1 && q.L[i] < s) i++; const k = (s - q.L[i - 1]) / Math.max(1e-6, q.L[i] - q.L[i - 1]); tmp.copy(q.P[i - 1]).lerp(q.P[i], MathUtils.clamp(k, 0, 1)); q.at ??= tmp.clone(); if (calm || q.t === 1) q.at.lerp(tmp, calm ? 1 : 1 - Math.exp(-14 * dt)); else q.at.lerp(tmp, 1 - Math.exp(-11 * dt)); cam.position.copy(q.at)
      const f = q.b.inside && !q.a.inside ? MathUtils.smoothstep(e, .35, 1) : q.a.inside && !q.b.inside ? MathUtils.smoothstep(e, .05, .6) : e; look.copy(q.look0).lerp(q.aim, f); cam.fov = q.fov + (q.to - q.fov) * (q.b.inside ? MathUtils.smoothstep(e, .55, 1) : MathUtils.smoothstep(e, 0, .5)); cam.lookAt(look); cam.updateProjectionMatrix()
      if (q.t === 1 && q.at.distanceTo(tmp) < .004) { trip = null; look.copy(q.aim); cam.position.copy(tmp); cam.fov = q.to; settle(q.b); if (q.b.via) open(q.b.via, false); if (q.a.via) open(q.a.via, false) } return true },
    jump(to) { const v = VIEWS[to]; trip = null; if (name === 'outside') back = null; name = to; touched(); if (v.inside) { look.copy(v.look); cam.position.copy(v.eye); cam.fov = lens(v); cam.lookAt(look); settle(v); ctl.update() } else { look.copy(v.look); cam.near = .1; ctl.enabled = true; cam.updateProjectionMatrix() } }, // without the flight: used while the car is moving
    refit() { if (!trip && name !== 'outside') { cam.fov = lens(VIEWS[name]); cam.updateProjectionMatrix() } }
  }; return api
}
