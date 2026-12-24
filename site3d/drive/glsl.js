// Small shader pieces every part of the outside world shares.
import { WAY } from './way.js'
export const MOVE = WAY + /* glsl */`
uniform vec3 uMove; varying vec3 vP; varying float vFar;
vec3 turned(vec3 p) { return vec3(p.x * uMove.y - p.z * uMove.z, p.y, p.x * uMove.z + p.z * uMove.y); }
vec3 bent(vec3 p) { vec4 w = lineAt(p.x); p = vec3(w.x - sin(w.w) * p.z, p.y + w.z, w.y + cos(w.w) * p.z); p.z += uMove.x; return turned(p); }
vec3 stand(vec3 p, float rig) { if (rig > 5000.) return bent(p); vec4 w = lineAt(p.x + rig); p = vec3(w.x - rig * cos(w.w) - sin(w.w) * p.z, p.y + w.z, w.y - rig * sin(w.w) + cos(w.w) * p.z); p.z += uMove.x; return turned(p); }   // part of something that does not bend, rig metres before its middle
float heading = 0.;   // which way the last placed piece runs
vec3 folded(vec3 p, vec3 f) { // houses: straight from joint to joint, meeting their neighbour at an angle, never curved. f: metres back to the last joint, on to the next one, and how much of this holds (0 at the kerb, 1 at the house fronts)
  if (f.z <= 0.) { heading = lineAt(p.x).w; return bent(p); } vec4 A = lineAt(p.x - f.x), B = lineAt(p.x + f.y); vec3 a = vec3(A.x - sin(A.w) * p.z, A.z, A.y + cos(A.w) * p.z), b = vec3(B.x - sin(B.w) * p.z, B.z, B.y + cos(B.w) * p.z), q = mix(a, b, f.x / (f.x + f.y)); heading = atan(b.z - a.z, b.x - a.x);
  if (f.z < 1.) { vec4 w = lineAt(p.x); q = mix(vec3(w.x - sin(w.w) * p.z, w.z, w.y + cos(w.w) * p.z), q, f.z); } q.y += p.y; q.z += uMove.x; return turned(q); }
vec3 facing(vec3 n) { return turned(vec3(n.x * cos(heading) - n.z * sin(heading), n.y, n.x * sin(heading) + n.z * cos(heading))); }
// bent: the road winds ahead of the car; steering slides and turns the whole world the other way
`
export const AIR = /* glsl */`
uniform vec3 uFogA, uFogB; uniform vec4 uFog; uniform sampler2D uSky; uniform float uSkyTurn, uSkyPower; varying vec3 vP; varying float vFar;
vec3 skyAt(vec3 d, float lod) {
#ifdef SKY
  float a = atan(d.z, d.x) + uSkyTurn; vec2 uv = vec2(a * .15915494 + .5, asin(clamp(d.y, -1., 1.)) * .31830989 + .5); return min(textureLod(uSky, uv, lod).rgb, vec3(uFog.w)) * uSkyPower;
#else
  return mix(uFogB, uFogA, pow(clamp(1. - d.y, 0., 1.), 3.));
#endif
}
vec3 air(vec3 c) { // far things fade into the sky behind them; low ones sooner
  vec3 d = normalize(vP - cameraPosition); float f = 1. - exp(-pow(max(0., vFar - uFog.y) * uFog.x, 1.25) * mix(1., exp(-max(0., vP.y) * uFog.z), .8)); return mix(c, skyAt(normalize(vec3(d.x, max(d.y, .015), d.z)), 3.), clamp(f, 0., 1.)); }
float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float noise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }
`
export const RIDGES = /* glsl */`
uniform vec3 uRidge; uniform vec4 uRidgeAt; uniform float uTurned;
vec3 ridges(vec3 c, vec3 d) { // hills behind hills, each paler than the one before; mist lies between them
  vec2 q = normalize(d.xz), r = vec2(q.x * cos(uTurned) - q.y * sin(uTurned), q.x * sin(uTurned) + q.y * cos(uTurned)); vec3 far = skyAt(normalize(vec3(d.x, .02, d.z)), 4.);
  for (int i = 0; i < 4; i++) { float k = float(i) / 3., f = mix(2.2, 4.2, k); vec2 p = r * f + vec2(17.3 * k, 5.1); float n = noise(p) * .56 + noise(p * 2.3) * .26 + noise(p * 5.1) * .12 + noise(p * 13.) * .05 + noise(p * 37.) * .018; float h = uRidgeAt.x * mix(1., uRidgeAt.y, k) * (.25 + 1.25 * n) - uRidgeAt.z * k; 
#ifdef TOWERS
    { float az = atan(d.z, d.x) * mix(34., 62., k) + 40. * k, c0 = floor(az), w = fract(az); float r = hash(vec2(c0, 3. + k)); h = uRidgeAt.x * mix(1., uRidgeAt.y, k) * (.15 + r * r * 1.1) * step(.10, w) * step(w, .62 + .36 * hash(vec2(c0, 9.))); if (r > .82) h = max(h, uRidgeAt.x * .9 * r * smoothstep(.030, .0, abs(w - .4)) ); }
#endif
    float a = smoothstep(-.0012, .0012, h - d.y); float haze = clamp(mix(uRidgeAt.w, .22, k) + smoothstep(0., .10, h - d.y) * .55, 0., 1.); c = mix(c, mix(uRidge * (.75 + .5 * noise(vec2(p.x * 21., d.y * 160.))), far, haze), a); }
  return c; }
`
export const OUT = /* glsl */`
#include <tonemapping_fragment>
#include <colorspace_fragment>
gl_FragColor.rgb += (hash(gl_FragCoord.xy * .731) - .5) / 255.;`
// Lamps and house fronts sliding over the paint: put in front of the car's own light calculation.
export const PASS_HEAD = /* glsl */`
uniform sampler2D uStrip; uniform vec4 uStripBox, uLampRow; uniform vec3 uLampTint; uniform float uPass, uGoS; 
// where the paint curves tightly a long stretch of roadside falls on one dot: take it from a smaller copy of the picture, so it does not sparkle
vec4 stripAt(vec3 P, vec3 R, float lod) { float left = step(R.z, 0.), w = mix(uStripBox.w, uStripBox.z, left); vec3 Q = P + R * ((w - P.z) / (abs(R.z) < .001 ? .001 : R.z)); lod = clamp(max(lod, log2(max(fwidth(Q.x) * 2048. / uStripBox.x, fwidth(Q.y) * 128. / uStripBox.y) + 1e-4)), 0., 6.); float v = Q.y / uStripBox.y, u = fract((Q.x + uGoS) / uStripBox.x), far = smoothstep(150., 40., abs(Q.x)); u = mix(1. - u, u, left); vec4 c = textureLod(uStrip, vec2(u, (clamp(v, .004, .996) + 1. - left) * .5), lod); return vec4(c.rgb * 1.7, c.a * step(0., v) * smoothstep(1., .94, v) * far); }
vec3 lampsAt(vec3 P, vec3 R, float rough) { if (R.y < .02) return vec3(0.); vec3 c = vec3(0.); vec3 Q = P + R * ((uLampRow.x - P.y) / R.y); float s = uLampRow.y, dx = mod(Q.x + uGoS - uLampRow.z + s * .5, s) - s * .5, k = .5 + rough * 9.; for (int i = 0; i < 2; i++) { float z = Q.z - (i == 0 ? -1. : 1.) * uLampRow.w + (i == 0 ? 0. : 0.); c += exp(-(dx * dx) / (k * k * .5) - z * z / (k * k * 1.6)) / (k * k) * .25; } return c * uLampTint * smoothstep(120., 30., abs(Q.x)); }
`
export const PASS_BODY = /* glsl */`
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
if (uPass > 0.) { vec3 Vw = normalize(cameraPosition - vWorld), Nw = normalize((vec4(geometryNormal, 0.) * viewMatrix).xyz), Rw = reflect(-Vw, Nw); vec4 s = stripAt(vWorld, Rw, material.roughness * 7.); radiance = mix(radiance, s.rgb, s.a * uPass) + lampsAt(vWorld, Rw, material.roughness) * uPass;
#ifdef USE_CLEARCOAT
  vec3 Cw = normalize((vec4(geometryClearcoatNormal, 0.) * viewMatrix).xyz); Rw = reflect(-Vw, Cw); s = stripAt(vWorld, Rw, .6); clearcoatRadiance = mix(clearcoatRadiance, s.rgb, s.a * uPass) + lampsAt(vWorld, Rw, .03) * uPass;
#endif
}
#endif
`
// What a mirror shows: on the road the picture of what is behind, standing still the surroundings, looked up by the direction the light comes from. The glass is set the way a driver sets it.
// Inside: through the rear window, past two head rests. Outside: the car's own flank along the inner edge. Needs pictureAt() from skin.js
export const BACK_HEAD = 'uniform sampler2D uBack; uniform mat4 uBackM; uniform float uBackOn, uStill; uniform vec3 uOwn;\n'
export const backBody = (P, inner) => /* glsl */`if (uBackOn > 0. || uStill > 0.) { vec3 Vb = normalize(${P} - cameraPosition), Nb = ${inner ? 'normalize(vec3(-.970, -.052, .235))' : `normalize((${P}.z > 0. ? vec3(-.979, .055, -.182) : vec3(-.915, .031, .388)) + vec3(0., (${P}.y - 1.07) * .7, (${P}.z - (${P}.z > 0. ? .872 : -.872)) * .9))`}, Rb = reflect(Vb, Nb), cb, lb; float dim = 1.;
if (uBackOn > 0.) { vec4 qb = uBackM * vec4(${P} + Rb * 26., 1.); vec2 ub = clamp(qb.xy / max(qb.w, .001) * .5 + .5, .003, .997); cb = texture2D(uBack, ub).rgb * step(0., qb.w) * .86; lb = texture2D(uBack, vec2(.5, .93)).rgb; }
else { cb = pictureAt(Rb, 0.) * .86; lb = pictureAt(normalize(vec3(-.4, .5, sign(${P}.z))), 6.); dim = 3.2; }
${inner ? `  vec3 Hb = ${P} + Rb * ((-1.30 - ${P}.x) / min(Rb.x, -.01)); vec2 eb = abs(Hb.yz - vec2(1.185, 0.)) - vec2(.150, .52) + .06; float db = length(max(eb, 0.)) - .06, hb = min(length((Hb.yz - vec2(.985, .36)) * vec2(1., .8)), length((Hb.yz - vec2(.985, -.36)) * vec2(1., .8))) - .095; cb = mix(cb * .72, vec3(.010, .0095, .009) * dim * (1. + 2. * smoothstep(.0, .2, db)), max(smoothstep(-.004, .006, db), smoothstep(.006, -.006, hb)));
` : `  { float sb = sign(${P}.z), ob = abs(${P}.z), go = max(-Rb.z * sb, 1e-4); vec3 low = ${P} + Rb * max(0., (ob - .772) / go), high = ${P} + Rb * max(0., (ob - .700) / go); float px = max(fwidth(low.y), .002);
    float a = smoothstep(-2.42, -2.36, low.x) * step(Rb.z * sb, -1e-4), b = smoothstep(-2.10, -1.95, high.x) * step(Rb.z * sb, -1e-4) * smoothstep(1.38, 1.36, high.y); vec3 own = uOwn * lb * (.22 + .55 * smoothstep(.35, .95, low.y)) + lb * .05, pane = lb * mix(.10, .30, smoothstep(.95, 1.35, high.y));
    own = mix(own, lb * .55, smoothstep(px, -px, abs(low.y - .962) - .008)); own *= 1. - .75 * smoothstep(px, -px, abs(low.x + .27) - .006); cb = low.y < .972 && a > 0. ? mix(cb, own, a) : mix(cb, pane, b); }
`}  outgoingLight = cb; }
#include <opaque_fragment>`
