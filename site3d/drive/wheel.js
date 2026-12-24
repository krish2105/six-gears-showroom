// What the pedals and the wheel do. The road's own bends are followed for you, so steering means: where on the road.
import { MathUtils } from 'three'
const clamp = MathUtils.clamp, damp = MathUtils.damp, BASE = 2.651, MASS = 1310, WATTS = 84600 * .84                 // wheelbase, kilograms with one person, 115 PS less what the gearbox eats
export function pilotSeat(P) { // P.room: how far the car may move to the right and left of its lane; P.top: fastest, metres per second
  const inp = { gas: 0, brake: 0, hand: 0, left: 0, right: 0, wheel: null }, s = { own: false, y: 0, yaw: 0, slip: 0, steer: 0, front: 0, side: 0, brake: 0, squeal: 0, edge: 0, soft: false, idle: 0, reverse: false }; let still = 0
  return { inp, s,
    take() { if (!s.own) { s.own = true; s.idle = 0 } }, give() { s.own = false; Object.assign(inp, { gas: 0, brake: 0, hand: 0, left: 0, right: 0, wheel: null }) },
    step(dt, v, near) { // -> new speed
      const ask = inp.wheel ?? inp.right - inp.left, rate = Math.abs(ask) > .01 ? 3.4 : 5.5; s.steer = inp.wheel === null ? s.steer + clamp(ask - s.steer, -rate * dt, rate * dt) : damp(s.steer, ask, 14, dt); s.edge = damp(s.edge, 0, 8, dt); s.soft = false
      if (!s.own) { const y = damp(s.y, 0, .8, dt), sp = Math.max(3, Math.abs(v)); s.yaw = damp(s.yaw, clamp((s.y - y) / Math.max(dt, 1e-3) / sp, -.2, .2), 5, dt); s.y = y; s.slip = damp(s.slip, 0, 4, dt); s.front = damp(s.front, 0, 6, dt); s.side = 0; s.brake = 0; s.squeal = 0; return null }
      const go = Math.abs(v), grip = P.wet ? 6.6 : 8.6, max = Math.min(.55, Math.atan(5.4 * BASE / Math.max(1, v * v))); s.front = s.steer * max
      let a = 0; const top = P.top ?? 28; if (inp.gas > 0 && v < 0) a += 4; else if (inp.gas > 0) a += inp.gas * Math.min(3.5, WATTS / MASS / Math.max(2, v)) * clamp((top - v) / 2.5, 0, 1)
      a -= Math.sign(v) * Math.min(go * 4, .16 + .0003 * v * v * 1.0 + (inp.gas ? 0 : .22)); let stop = inp.brake * grip * .92 + inp.hand * grip * .5; s.brake = inp.brake || inp.hand ? 1 : 0
      if (v < .15 && inp.brake > 0) { still += dt; if (still > .45) s.reverse = true } else if (inp.brake === 0) { still = 0 } if (inp.gas > 0) s.reverse = false
      if (s.reverse && inp.brake > 0 && !inp.hand) { a = v > -3.2 ? -1.7 : 0; stop = 0; s.brake = 0 } if (s.reverse && inp.gas === 0 && inp.brake === 0 && v < 0) a = Math.min(2.4, -v / Math.max(dt, .001))
      let n = v + a * dt; if (stop) n = Math.abs(n) < stop * dt ? 0 : n - Math.sign(n) * stop * dt
      if (near && n > 0) { const free = Math.max(0, near.gap - 1.4), lim = Math.max(0, near.speed) + Math.sqrt(2 * 7.5 * free) * (near.speed < 0 ? .75 : 1); if (n > lim) { n = Math.max(lim, n - 9.5 * dt); s.soft = true; s.brake = 1 } } // never into the back of somebody
      const turn = n / BASE * Math.tan(s.front); s.yaw += turn * dt; if (Math.abs(ask) < .02) s.yaw = damp(s.yaw, 0, 1.9 * Math.min(1, go / 5), dt); s.yaw = clamp(s.yaw, -.42, .42); s.side = n * turn
      s.slip = damp(s.slip, inp.hand && go > 4 ? clamp(s.steer * .34 + (Math.abs(s.steer) < .05 ? .02 : 0), -.34, .34) * Math.min(1, go / 11) : clamp(s.side * .0045, -.03, .03), inp.hand ? 3.2 : 4.5, dt)
      s.y -= n * Math.sin(s.yaw) * dt; let [r, l] = P.room; if (near && near.right < near.left) { r = Math.max(r, Math.min(near.right, s.y + 2 * dt)); l = Math.min(l, Math.max(near.left, s.y - 2 * dt)) }   // nor into the side of somebody next to us
      if (s.y > l || s.y < r) { const over = s.y > l ? -1 : 1; s.y = clamp(s.y, r, l); if (s.yaw * over < 0) s.yaw = damp(s.yaw, 0, 7, dt); s.edge = Math.min(1, go / 8); if (n > 0) n -= Math.min(n, 1.6 * dt) }
      s.squeal = clamp((inp.hand && go > 3 ? .8 : 0) + (stop > grip * .8 && go > 7 ? .35 : 0) + (Math.abs(s.side) - 4.4) * .5, 0, 1) * (P.wet ? .25 : 1); return n } }
}
