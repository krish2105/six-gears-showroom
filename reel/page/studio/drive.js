import { B as e, Cn as t, D as n, Dt as r, Hn as i, L as a, Ln as o, Mn as s, R as c, T as l, Tt as u, V as d, ar as f, d as p, dt as m, er as h, et as g, f as _, ft as v, kn as y, lt as b, nr as x, pt as S, s as C, tr as w, tt as T, wt as E } from "./three.core.js";
import { n as ee, r as D, t as O } from "./meshopt_decoder.module.js";
import { i as k, r as A, s as j, t as M } from "./glsl.js";
// site3d/drive/places.js
var N = [
	.62,
	.62,
	.6
], te = [
	.6,
	.4,
	.05
], ne = {
	city: {
		name: "City in the rain",
		where: "Station Road",
		out: 26,
		exposure: 1.5,
		inside: 2.1,
		env: 1.7,
		screens: 1,
		lamp: 1,
		speeds: [
			0,
			6,
			11,
			16
		],
		bend: 45e-5,
		hill: 0,
		bendAt: 260,
		fogA: [
			.06,
			.05,
			.048
		],
		fogB: [
			.01,
			.011,
			.018
		],
		fog: [
			.0062,
			6,
			.03
		],
		wet: 1,
		rain: 1,
		rainTint: [
			.62,
			.6,
			.6
		],
		tar: [
			.42,
			.42,
			.45
		],
		strip: {
			high: 13,
			left: 5,
			right: 17
		},
		lampRow: [
			8,
			32,
			16,
			0
		],
		lampAt: 1.4,
		lampTint: [
			9,
			6.2,
			3.6
		],
		sweep: [32, 16],
		lanes: [
			[
				2.32,
				.13,
				1,
				0,
				...N
			],
			[
				-1.9,
				.12,
				3,
				6,
				...N
			],
			[
				-5.95,
				.13,
				1,
				0,
				...te
			],
			[
				-8.05,
				.13,
				1,
				0,
				...te
			],
			[
				-11.3,
				.12,
				3,
				6,
				...N
			],
			[
				-14.3,
				.13,
				1,
				0,
				...N
			]
		],
		follow: {
			at: [
				-6.6,
				1.72,
				1.25
			],
			to: [
				1.7,
				.92,
				-.12
			],
			fov: 44
		},
		glow: 1,
		head: 1,
		sound: {
			rain: .9,
			city: .5
		},
		night: 1,
		ambient: [
			.42,
			.33,
			.26
		],
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["rickshaw"],
				34
			],
			[
				-3.7,
				1,
				9,
				5,
				[
					"saloon",
					"rickshaw",
					"bus",
					"estate"
				]
			],
			[
				-9.7,
				-1,
				9,
				5,
				[
					"saloon",
					"estate",
					"rickshaw"
				]
			],
			[
				-12.9,
				-1,
				7.5,
				5,
				[
					"rickshaw",
					"lorry",
					"saloon",
					"bus"
				]
			]
		]
	},
	hills: {
		name: "Monsoon hills",
		where: "Ghat road",
		out: 21,
		sky: "hills",
		skyTurn: 0,
		exposure: .92,
		inside: 1.6,
		screens: .35,
		lamp: .3,
		speeds: [
			0,
			6,
			11,
			16
		],
		bend: .0021,
		hill: 22e-5,
		bendAt: 70,
		env: 1,
		fog: [
			.0074,
			10,
			.012
		],
		skyMax: 8,
		wet: .8,
		rain: .8,
		rainTint: [
			.62,
			.64,
			.66
		],
		tar: [
			.62,
			.62,
			.64
		],
		strip: {
			high: 10,
			left: 3.4,
			right: 7.6
		},
		ridge: {
			color: [
				.05,
				.075,
				.05
			],
			at: [
				.23,
				.52,
				.035,
				.86
			],
			turn: 1
		},
		wind: {
			fern: 2,
			bush: 1.5
		},
		lanes: [
			[
				1.86,
				.11,
				1,
				0,
				...N
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...N
			],
			[
				-5.32,
				.11,
				1,
				0,
				...N
			]
		],
		follow: {
			at: [
				-6.4,
				1.8,
				1.35
			],
			to: [
				1.9,
				.98,
				-.35
			],
			fov: 45
		},
		glow: 1,
		pulse: .3,
		head: .6,
		headPower: .18,
		tail: .5,
		sound: {
			rain: .8,
			wind: .4
		},
		night: .75,
		ambient: [
			.75,
			.78,
			.8
		],
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["lorry"],
			62
		], [
			-3.55,
			-1,
			10,
			4,
			[
				"saloon",
				"lorry",
				"estate",
				"bus"
			]
		]]
	},
	coast: {
		name: "Coast at sunset",
		where: "Beach Road",
		out: 29,
		sky: "coast",
		skyTurn: 1.117,
		exposure: .82,
		inside: 1.5,
		screens: .5,
		lamp: .5,
		speeds: [
			0,
			7,
			13,
			19
		],
		bend: 5e-4,
		hill: 0,
		bendAt: 210,
		env: 1,
		fog: [
			.0016,
			20,
			.05
		],
		skyMax: 40,
		sun: {
			dir: [
				.878,
				.108,
				-.467
			],
			color: [
				58,
				25,
				7.5
			]
		},
		sunShare: .42,
		wet: 0,
		tar: [
			.95,
			.92,
			.9
		],
		strip: {
			high: 10,
			left: 6,
			right: 8.6
		},
		ridge: {
			color: [
				.055,
				.06,
				.085
			],
			at: [
				.03,
				.6,
				.012,
				.55
			],
			turn: 0
		},
		sea: {
			from: 23.5,
			to: 900,
			level: -2.02,
			foam: 1.6,
			deep: [
				.012,
				.04,
				.055
			]
		},
		wind: {
			coconut: 2.2,
			bush: 1.5
		},
		lanes: [
			[
				1.95,
				.11,
				1,
				0,
				...N
			],
			[
				-1.75,
				.12,
				3,
				4.5,
				...N
			],
			[
				-5.45,
				.11,
				1,
				0,
				...N
			]
		],
		follow: {
			at: [
				-6.5,
				1.55,
				1.5
			],
			to: [
				1.9,
				.95,
				-.55
			],
			fov: 45
		},
		glow: 1.2,
		pulse: .35,
		head: 1,
		headPower: .1,
		tail: .3,
		sound: {
			sea: .8,
			wind: .4
		},
		night: .5,
		ambient: [
			.5,
			.44,
			.42
		],
		sunOn: [
			1.5,
			.62,
			.2
		],
		lanesUsed: [[
			0,
			1,
			0,
			1,
			["rickshaw"],
			70
		], [
			-3.6,
			-1,
			11,
			4,
			[
				"saloon",
				"estate",
				"rickshaw",
				"bus"
			]
		]]
	},
	dubai: {
		name: "Dubai",
		where: "Exit 47",
		out: 33,
		sky: "dubai",
		skyTurn: -2.4089,
		exposure: 1.4,
		inside: 1.6,
		screens: .35,
		lamp: .3,
		speeds: [
			0,
			11,
			20,
			28
		],
		bend: 16e-5,
		hill: 0,
		bendAt: 420,
		env: 1,
		fog: [
			.00125,
			40,
			.01
		],
		skyMax: 40,
		sun: {
			dir: [
				-.9388,
				.329,
				.0987
			],
			color: [
				60,
				48,
				34
			]
		},
		sunShare: .72,
		wet: 0,
		tar: [
			1,
			.98,
			.95
		],
		strip: {
			high: 46,
			left: 50,
			right: 30
		},
		ridge: {
			color: [
				.16,
				.17,
				.19
			],
			at: [
				.1,
				.55,
				.01,
				.72
			],
			turn: 0,
			city: !0
		},
		wind: {
			date: 1.4,
			bush: 1
		},
		lanes: [
			[
				-1.75,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				1.85,
				.15,
				3,
				9,
				...N
			],
			[
				5.5,
				.15,
				3,
				9,
				...N
			],
			[
				9.15,
				.15,
				3,
				9,
				...N
			],
			[
				13.4,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				20.8,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			],
			[
				24.6,
				.15,
				3,
				9,
				...N
			],
			[
				28.25,
				.15,
				3,
				9,
				...N
			],
			[
				31.9,
				.15,
				3,
				9,
				...N
			],
			[
				35.4,
				.15,
				1,
				0,
				.62,
				.42,
				.04
			]
		],
		follow: {
			at: [
				-6.7,
				1.5,
				-1.35
			],
			to: [
				2.2,
				1.12,
				.55
			],
			fov: 47
		},
		glow: 0,
		pulse: .35,
		head: 0,
		tail: .2,
		sound: { wind: .7 },
		night: 0,
		ambient: [
			.36,
			.4,
			.48
		],
		sunOn: [
			2.3,
			1.9,
			1.4
		],
		lanesUsed: [
			[
				0,
				1,
				0,
				1,
				["estate"],
				58
			],
			[
				3.65,
				1,
				22,
				5,
				[
					"saloon",
					"estate",
					"bus"
				]
			],
			[
				7.3,
				1,
				26,
				5,
				["saloon", "estate"]
			],
			[
				10.95,
				1,
				30,
				4,
				["saloon", "estate"]
			],
			[
				22.7,
				-1,
				28,
				5,
				["saloon", "estate"]
			],
			[
				26.4,
				-1,
				25,
				5,
				["saloon", "estate"]
			],
			[
				30.1,
				-1,
				22,
				5,
				[
					"saloon",
					"bus",
					"estate"
				]
			],
			[
				33.6,
				-1,
				19,
				4,
				[
					"lorry",
					"saloon",
					"bus"
				]
			]
		]
	}
};
function re(e, t) {
	return {
		uGo: { value: 0 },
		uTime: { value: 0 },
		uBend: { value: new h() },
		uFogA: { value: new _(...e.fogA ?? [
			0,
			0,
			0
		]) },
		uFogB: { value: new _(...e.fogB ?? [
			0,
			0,
			0
		]) },
		uFog: { value: new x(...e.fog, e.skyMax ?? 60) },
		uSky: { value: t ?? null },
		uSkyTurn: { value: e.skyTurn ?? 0 },
		uSkyPower: { value: e.skyPower ?? 1 },
		uClip: { value: -99 },
		uSpeed: { value: 0 },
		uRun: { value: 0 },
		uTurned: { value: 0 }
	};
}
var P = (e, t = {}) => ({
	...e ? { SKY: "" } : {},
	...t
});
async function F(e, { color: n = !1, repeat: r = !1, aniso: a = 4, mips: o = !0, flip: s = !0 } = {}) {
	let c = await new i().loadAsync(e);
	return c.flipY = s, c.colorSpace = n ? y : "", c.wrapS = r ? t : p, c.wrapT = r === "both" ? t : p, c.anisotropy = a, c.generateMipmaps = o, c.minFilter = o ? T : g, c;
}
function ie(e, t, n) {
	let r = new v(new o(900, 48, 24), new s({
		uniforms: {
			...e,
			...n ? {
				uRidge: { value: new _(...n.color) },
				uRidgeAt: { value: new x(...n.at) }
			} : {}
		},
		defines: P(t, n?.city ? { TOWERS: "" } : {}),
		side: 1,
		depthWrite: !1,
		depthTest: !1,
		vertexShader: "varying vec3 vP; varying float vFar; void main() { vP = position + cameraPosition; vFar = 0.; gl_Position = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.); }",
		fragmentShader: M + (n ? j : "") + `void main() { vec3 d = normalize(vP - cameraPosition); vec3 c = skyAt(d, 0.); ${n ? "if (d.y < .5) c = ridges(c, d);" : ""} gl_FragColor = vec4(c, 1.);` + k + "}"
	}));
	return r.frustumCulled = !1, r.renderOrder = -20, r.layers.enable(2), r;
}
function ae(e, t, n, r, i) {
	let o = (n) => n === 1 ? I(e, t) : new s({
		uniforms: {
			...e,
			uSheet: { value: r },
			uEmit: { value: i.emit * (i.glowKeep ?? .8) },
			uTop: { value: i.top },
			uFlicker: { value: 1 }
		},
		defines: P(t, n === 2 ? { GLASS: "" } : {}),
		side: 2,
		vertexShader: `${A} attribute vec4 color; varying vec2 vUv; varying vec3 vL; varying vec3 vN; void main() { vUv = uv; vL = color.rgb; vN = normal; vec3 p = bent((modelMatrix * vec4(position, 1.)).xyz); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${M} uniform sampler2D uSheet; uniform float uEmit, uTop, uClip; varying vec2 vUv; varying vec3 vL, vN; void main() { if (vP.y < uClip) discard; vec4 t = texture2D(uSheet, vUv); 
#ifdef GLASS
  vec3 V = normalize(cameraPosition - vP), N = normalize(vN); if (dot(N, V) < 0.) N = -N; vec3 R = reflect(-V, N); float g = 1. - t.a, f = .16 + .84 * pow(1. - max(dot(N, V), 0.), 5.); vec3 c = t.rgb * vL * vL * uTop * mix(1., .55, g) + skyAt(normalize(vec3(R.x, max(R.y, -.05) * (1. + .02 * sin(vP.y * 1.7)), R.z)), 2.5) * g * f * 1.1;
#else
  vec3 c = t.rgb * vL * vL * uTop + t.rgb * (1. - t.a) * uEmit;
#endif
  gl_FragColor = vec4(air(c), 1.);` + k + "}"
	}), c = {}, l = new a(), u = [];
	n.scene.updateMatrixWorld(!0);
	let d = [];
	n.scene.traverse((e) => {
		e.isMesh && d.push(e);
	});
	for (let e = 0; e < 3; e++) {
		let e = new a();
		for (let t of d) {
			let n = new v(t.geometry, c[t.material.name] ??= o(+t.material.name.slice(4) || 0));
			n.matrixAutoUpdate = !1, n.matrix.copy(t.matrixWorld), n.frustumCulled = !1, n.layers.enable(2), e.add(n);
		}
		l.add(e), u.push(e);
	}
	return {
		g: l,
		copies: u,
		move(e, t) {
			let n = i.L, r = -n - 34, a = t.getWorldDirection(new w());
			u.forEach((i, o) => {
				let s = ((o * n - e - r) % (3 * n) + 3 * n) % (3 * n) + r;
				i.position.x = s, i.visible = (a.x > -.35 || s < t.position.x + 12) && (a.x < .35 || s + n > t.position.x - 12);
			});
		}
	};
}
var I = (e, t) => new s({
	uniforms: e,
	defines: P(t),
	side: 2,
	transparent: !0,
	depthWrite: !1,
	vertexShader: `${A} varying vec2 vUv; void main() { vUv = uv; vec3 p = bent((modelMatrix * vec4(position, 1.)).xyz); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
	fragmentShader: `${M} uniform float uTime; varying vec2 vUv; void main() { vec2 a = fract(vUv * 1.); float y = vUv.y, t = uTime; float n = noise(vec2(vUv.x * 13., y * 7. + t * 2.3)) * .55 + noise(vec2(vUv.x * 34. + 7., y * 15. + t * 3.4)) * .45, edge = smoothstep(0., .22, vUv.x + (n - .5) * .25) * smoothstep(1., .78, vUv.x + (n - .5) * .25); float al = smoothstep(.22, .72, n) * edge * .92; vec3 c = skyAt(vec3(0., 1., 0.), 5.) * mix(.55, 1.05, n); gl_FragColor = vec4(air(c), al);` + k + "}"
});
function oe(t, n, r, i) {
	let a = L(), o = r.length * 3, c = new Float32Array(o * 4), l = new Float32Array(o * 2);
	for (let e = 0; e < 3; e++) r.forEach(([t, n, a, o, s], u) => {
		let d = e * r.length + u;
		c.set([
			t + e * i,
			a,
			-n,
			o
		], d * 4), l.set([s, u * .618 % 1], d * 2);
	});
	a.setAttribute("at", new e(c, 4)), a.setAttribute("way", new e(l, 2)), a.instanceCount = o;
	let u = new v(a, new s({
		uniforms: {
			...t,
			uLoop: { value: i * 3 },
			uFrom: { value: -i - 34 }
		},
		defines: P(n),
		transparent: !0,
		depthWrite: !1,
		side: 2,
		vertexShader: `${A} ${R} attribute vec4 at; attribute vec2 way; varying vec2 vQ, vS; void main() { vec3 p = bent(vec3(rolled(at.x), at.yz)); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vQ = position.xy; vS = way; q.xy += position.xy * vec2(1., .42) * at.w; gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${M} uniform float uTime; varying vec2 vQ, vS; void main() { float r = length(vQ); if (r > 1.) discard; vec2 p = vQ * vec2(2.2, 1.2) + vS.y * 40. + vec2(uTime * .025, 0.); float n = noise(p) * .6 + noise(p * 2.7 + uTime * .03) * .3 + noise(p * 6.) * .1, a = smoothstep(1., .15, r) * smoothstep(.22, .78, n) * vS.x * smoothstep(4., 22., vFar); vec3 d = normalize(vP - cameraPosition); gl_FragColor = vec4(skyAt(normalize(vec3(d.x, .05, d.z)), 4.) * 1.02, a);` + k + "}"
	}));
	return u.frustumCulled = !1, u.renderOrder = 4, u;
}
function se(e, t, n, i) {
	let a = new r(1, 1, 60, 40), o = a.attributes.position;
	for (let e = 0; e < o.count; e++) {
		let t = o.getX(e) * 2, r = o.getY(e) + .5;
		o.setXYZ(e, Math.sign(t) * t * t * 850 + 40, n.level, -(n.from + (n.to - n.from) * r * r));
	}
	a.computeBoundingSphere();
	let c = new v(a, new s({
		uniforms: {
			...e,
			uSunDir: { value: new w(...i.dir) },
			uSunColor: { value: new _(...i.color) },
			uDeep: { value: new _(...n.deep) },
			uShore: { value: new h(n.from, n.foam) }
		},
		defines: P(t),
		side: 2,
		vertexShader: "uniform vec2 uBend; varying vec3 vP; varying float vFar; varying vec2 vW; float arc(float x) { float a = abs(x), q = min(a, 260.); return q * (2. * a - q); } void main() { vec3 q0 = position; vW = vec2(position.x, -position.z); q0.z += uBend.x * arc(q0.x); vP = q0; vec4 q = viewMatrix * vec4(q0, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }",
		fragmentShader: `${M} uniform float uTime, uRun; uniform vec3 uSunDir, uSunColor, uDeep; uniform vec2 uShore; varying vec2 vW;
vec3 wave(vec2 p, vec2 d, float f, float s, float t) { float a = dot(p, d) * f + t * s; float c = sin(a); return vec3(d * f * cos(a) * exp(c - 1.), exp(c - 1.)); }
void main() { vec2 w = vec2(vW.x + uRun, vW.y); float t = uTime, far = vFar; vec2 g = vec2(0.); float h = 0., a = .30, f = .22; vec2 d = normalize(vec2(.18, -1.)); for (int i = 0; i < 9; i++) { vec3 q = wave(w + g * .6, d, f, 1.05 * sqrt(f * 9.8) * .55, t); float k = smoothstep(2.6 / max(f, .01) * 32., 0., far); g += q.xy * a * mix(.35, 1., k); h += q.z * a; a *= .70; f *= 1.55; d = normalize(mat2(.76, -.65, .65, .76) * d + vec2(0., -.35)); }
  float small = noise(w * 2.1 + t * .7) - noise(w * 2.1 + vec2(.35, 0.) + t * .7), small2 = noise(w * 2.1 + t * .7 + 9.) - noise(w * 2.1 + vec2(0., .35) + t * .7 + 9.); g += vec2(small, small2) * .5 * smoothstep(160., 10., far);
  vec3 V = normalize(cameraPosition - vP), N = normalize(vec3(-g.x * .42, 1., g.y * .42)); N = normalize(mix(N, vec3(0., 1., 0.), smoothstep(60., 700., far) * .62)); float cv = max(dot(N, V), .02), fr = .02 + .98 * pow(1. - cv, 5.); vec3 R = reflect(-V, N); R.y = abs(R.y) + .015; R = normalize(R); vec3 c = mix(uDeep * (1. + .8 * h), skyAt(R, 3.), fr);
  float s = max(dot(R, uSunDir), 0.); c += uSunColor * (pow(s, 900.) * 1.6 + pow(s, 140.) * .10) * smoothstep(0., .2, fr + .1);
  float shore = vW.y - uShore.x, swash = uShore.y * (1.3 + .55 * sin(t * .55 + noise(vec2(w.x * .06, 1.)) * 6.) + .7 * noise(vec2(w.x * .21, t * .12))), line = smoothstep(1.2, 0., abs(shore - swash)) + smoothstep(1.6, 0., abs(shore - swash * 2.1 - 2.)) * .55 + smoothstep(2.2, 0., abs(shore - swash * 3.4 - 6.)) * .3, bub = noise(w * vec2(1.7, 3.4)) * .6 + noise(w * vec2(5., 7.) + t * .4) * .5; float foam = clamp(line * smoothstep(.30, .78, bub + line * .22), 0., 1.); c = mix(c, skyAt(vec3(0., 1., 0.), 6.) * 1.25 + uSunColor * .008, foam * .85); float al = smoothstep(swash - 1.1, swash + .4, shore); if (al < .01) discard;
  gl_FragColor = vec4(air(c), al);` + k + "}",
		transparent: !0
	}));
	return c.frustumCulled = !1, c.renderOrder = -1, c;
}
var L = () => {
	let e = new d();
	return e.setAttribute("position", new C(new Float32Array([
		-1,
		-1,
		0,
		1,
		-1,
		0,
		1,
		1,
		0,
		-1,
		1,
		0
	]), 3)), e.setIndex([
		0,
		1,
		2,
		0,
		2,
		3
	]), e;
}, R = "uniform float uGo, uLoop, uFrom; float rolled(float x) { return mod(x - uGo - uFrom, uLoop) + uFrom; }";
function ce(t, n, r, i = 1) {
	let a = L(), o = r.glow.length * 3, c = new Float32Array(o * 4), l = new Float32Array(o * 3);
	for (let e = 0; e < 3; e++) r.glow.forEach((t, n) => {
		let i = e * r.glow.length + n;
		c.set([
			t[0] + e * r.L,
			t[2],
			-t[1],
			t[3]
		], i * 4), l.set(t.slice(4, 7), i * 3);
	});
	a.setAttribute("at", new e(c, 4)), a.setAttribute("tint", new e(l, 3)), a.instanceCount = o;
	let u = new v(a, new s({
		uniforms: {
			...t,
			uLoop: { value: r.L * 3 },
			uFrom: { value: -r.L - 34 },
			uGain: { value: i }
		},
		defines: P(n),
		transparent: !0,
		depthWrite: !1,
		blending: 2,
		vertexShader: `${A} ${R} attribute vec4 at; attribute vec3 tint; varying vec2 vQ; varying vec3 vC; void main() { vec3 p = bent(vec3(rolled(at.x), at.yz)); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vC = tint; vQ = position.xy; float s = at.w * (1. + vFar * .010); q.xy += position.xy * s; q.z += min(.4, s * .4); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${M} uniform float uGain; varying vec2 vQ; varying vec3 vC; void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 34.) * 2.2 + pow(1. - r, 3.) * .16; float f = exp(-pow(max(0., vFar - uFog.y) * uFog.x, 1.25) * .6); gl_FragColor = vec4(vC * a * uGain * f, 1.);` + k + "}"
	}));
	return u.frustumCulled = !1, u.renderOrder = 8, u.layers.enable(2), u;
}
function le(t, n, r, i, a, o, c) {
	let l = L(), u = r.length, d = new Float32Array(u * 4), f = new Float32Array(u * 3);
	r.forEach(([e, t, n, r, i, a = 1], o) => {
		d.set([
			e,
			n,
			-t,
			r
		], o * 4), f.set([
			i,
			a,
			o * .618 % 1
		], o * 3);
	}), l.setAttribute("at", new e(d, 4)), l.setAttribute("way", new e(f, 3)), l.instanceCount = u;
	let p = new v(l, new s({
		uniforms: {
			...t,
			uLoop: { value: o },
			uFrom: { value: c },
			uTree: { value: a },
			uSize: { value: new h(i.size, i.top) },
			uWind: { value: i.wind ?? 1 }
		},
		defines: P(n),
		side: 2,
		alphaToCoverage: !0,
		vertexShader: `${A} ${R} uniform vec2 uSize; uniform float uTime, uWind; attribute vec4 at; attribute vec3 way; varying vec2 vUv; varying vec3 vWay; void main() { vec3 base = vec3(rolled(at.x), at.yz); vec3 p = bent(base); vec3 to = cameraPosition - p; float a = atan(-to.z, to.x) - way.x; vWay = vec3(a / .78539816, way.y, 0.); vec3 right = normalize(vec3(-to.z, 0., to.x)) * -1.; float s = uSize.x * at.w; vUv = position.xy * .5 + .5; float sway = sin(uTime * 1.3 + way.z * 40. + base.x * .1) * .012 * uWind * vUv.y * vUv.y * s; p += right * (position.x * s * .5 + sway); p.y += vUv.y * s; vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${M} uniform sampler2D uTree; uniform vec2 uSize; uniform float uClip; varying vec2 vUv; varying vec3 vWay; vec4 view(float i) { i = mod(i, 8.); vec2 c = vec2(mod(i, 4.), floor(i / 4.)); vec2 uv = clamp(vUv, .004, .996); return texture2D(uTree, vec2((c.x + uv.x) / 4., 1. - (c.y + 1. - uv.y) / 2.)); } void main() { if (vP.y < uClip) discard; float i = floor(vWay.x), f = smoothstep(.3, .7, fract(vWay.x)); vec4 a = view(i), b = view(i + 1.), t = mix(a, b, f); float al = t.a; al = clamp((al - .42) / max(fwidth(al), .0001) + .5, 0., 1.); if (al < .06) discard; vec3 c = t.rgb * t.rgb * uSize.y * vWay.y; gl_FragColor = vec4(air(c), al);` + k + "}"
	}));
	return p.frustumCulled = !1, p.layers.enable(2), p;
}
function ue(e, t, n, i, a, o) {
	let [c, l] = i.road, u = l - c, d = new r(1, 1, 150, 1);
	{
		let e = d.attributes.position;
		for (let t = 0; t < e.count; t++) {
			let n = e.getX(t) + .5, r = -70 + 420 * (n < .25 ? n : .25 + (n - .25) * (n - .25) * .95 + (n - .25) * .29);
			e.setXYZ(t, r, 0, -(c + (.5 + e.getY(t)) * u));
		}
		d.computeBoundingSphere();
	}
	let f = n.lanes, p = n.wet ?? 0, h = {
		...e,
		uL: { value: i.L },
		uTop: { value: i.top },
		uRoad: { value: a },
		uTar: { value: o.color },
		uTarN: { value: o.normal },
		uMirror: { value: null },
		uMirrorM: { value: new m() },
		uMirrorOn: { value: 0 },
		uWet: { value: p },
		uRain: { value: n.rain ?? 0 },
		uShade: { value: null },
		uShadeM: { value: new m() },
		uSun: { value: new x(...n.sun?.dir ?? [
			0,
			1,
			0
		], n.sunShare ?? 0) },
		uTone: { value: new _(...n.tar ?? [
			1,
			1,
			1
		]) },
		uHead: { value: 0 },
		uTail: { value: 0 }
	}, g = f.map(([e, t, n, r, i, a, o]) => `{ float e = fwidth(vP.z) * .7 + .004, a = smoothstep(${(t / 2).toFixed(3)} + e, ${(t / 2).toFixed(3)} - e, abs(q.y - (${(-e).toFixed(3)})));${r ? ` float t = mod(q.x, ${(n + r).toFixed(2)}), ex = fwidth(vP.x) + .01; a *= smoothstep(-ex, ex, t) * smoothstep(${n.toFixed(2)} + ex, ${n.toFixed(2)} - ex, t);` : ""} mark = mix(mark, vec4(${i.toFixed(3)}, ${a.toFixed(3)}, ${o.toFixed(3)}, 1.), a * wear); }`).join("\n"), y = new v(d, new s({
		uniforms: h,
		defines: P(t, n.sun ? { SUN: "" } : {}),
		extensions: {},
		vertexShader: `${A} void main() { vec3 p = bent(position); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${M} uniform vec2 uBend; float arc(float x) { float a = abs(x), q = min(a, 260.); return q * (2. * a - q); } uniform float uGo, uL, uTop, uTime, uMirrorOn, uWet, uRain, uSpeed, uHead, uTail; uniform vec4 uSun; uniform vec3 uTone; uniform sampler2D uRoad, uTar, uTarN, uMirror, uShade; uniform mat4 uMirrorM, uShadeM;
vec2 ripple(vec2 p, float t) { vec2 c = floor(p), n = vec2(0.); for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { vec2 g = c + vec2(i, j); float h = hash(g), k = fract(t + h); vec2 d = p - g - vec2(hash(g + 7.1), hash(g + 3.7)); float r = length(d), w = sin((r - k * 1.1) * 26.) * exp(-abs(r - k * 1.1) * 9.) * (1. - k) * step(r, 1.2); n += d / max(r, .02) * w; } return n; }
void main() {
  float flat_ = vP.z - uBend.x * arc(vP.x); vec2 q = vec2(vP.x + uGo, flat_); vec3 V = normalize(cameraPosition - vP);
  vec3 tar = texture2D(uTar, q / 3.2).rgb, big = texture2D(uTar, q.yx / 17. + .37).rgb; float patchy = noise(q * vec2(.11, .5)); tar = tar * mix(.72, 1.18, big.r * 2.2) * mix(.88, 1.08, patchy) * uTone;
  float track = (abs(mod(flat_ + 1.75 + 35., 3.5) - 1.75) - .78) / .30; track = exp(-track * track); tar *= 1. - .10 * track;                                      // darker where tyres run
  vec4 mark = vec4(0.); float wear = .55 + .45 * smoothstep(.16, .42, texture2D(uTar, q / 1.7).g + patchy * .16);
  ${g}
  vec3 base = mix(tar, mark.rgb, mark.a * .9), l = texture2D(uRoad, vec2(fract(q.x / uL), (${(-c).toFixed(3)} - flat_) / ${u.toFixed(3)})).rgb; l = l * l * uTop;
#ifdef SUN
  { vec4 s = uShadeM * vec4(vP, 1.); vec3 c = s.xyz / s.w * .5 + .5; float lit = 1.; if (c.x > 0. && c.x < 1. && c.y > 0. && c.y < 1.) { lit = 0.; for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) lit += step(c.z - .0022, texture2D(uShade, c.xy + vec2(i, j) * .0011).r); lit /= 9.; } l *= mix(1. - uSun.w, 1., lit); }
#endif
  if (uHead > 0.) { float d = vP.x - 2.2, near = smoothstep(.1, 3., d); vec2 z = (vec2(flat_) + vec2(.62, -.62)) / (.45 + .135 * max(d, 0.)); l += uHead * vec3(1., .97, .90) * near * (exp(-z.x * z.x) + exp(-z.y * z.y)) * 26. / (26. + d * d) * smoothstep(75., 25., d); }
  if (uTail > 0.) { float d = clamp(-2.25 - vP.x, 0., 30.); l += uTail * vec3(1., .05, .03) * smoothstep(0., .5, d) * exp(-d * .55) * exp(-flat_ * flat_ * .5) * .42; }
  float pool = smoothstep(.40, .66, noise(q * vec2(.13, .55)) * .62 + noise(q * vec2(.6, 1.7)) * .38 + track * .07), wet = uWet * mix(.45, 1., pool); vec3 n2 = texture2D(uTarN, q / 3.2).xyz * 2. - 1.; vec2 bump = n2.xy * mix(1., .10, pool * uWet) * mix(.35, .16, uWet); if (uRain > 0. && vFar < 40.) bump += ripple(q * 5.5, uTime * 1.6) * uRain * .10 * smoothstep(40., 8., vFar) * mix(.35, 1., pool);
  base *= mix(1., .46, wet); vec3 c = base * l;
  float cosV = max(V.y, .001), fres = .02 + .98 * pow(1. - cosV, 5.); vec3 R = reflect(-V, normalize(vec3(bump.x * .5, 1., bump.y * .5)));
  vec3 refl; float lod = mix(4.2, .6, pool * uWet);
  if (uMirrorOn > 0.) { vec4 s = uMirrorM * vec4(vP.x, 0., vP.z, 1.); vec2 uv = s.xy / s.w * .5 + .5; float reach = mix(.055, .012, pool) * (.35 + 5. / (vFar + 4.)); uv += bump * vec2(.05, .12) * (.3 + 3. / (vFar + 3.)); refl = vec3(0.); float k = 0.; for (int i = -3; i <= 3; i++) { float f = float(i) / 3., wg = exp(-f * f * 1.6); refl += textureLod(uMirror, clamp(uv + vec2(0., f * reach), .002, .998), lod).rgb * wg; k += wg; } refl /= k; }
  else { refl = min(skyAt(vec3(R.x, abs(R.y), R.z), 5.), vec3(1.6)) * mix(1., .42, uWet); refl *= mix(clamp(dot(l, vec3(.5)), .25, 1.), 1., uWet); }
  c += refl * fres * mix(.10, 1., wet) * mix(1., 1.6, uWet);
  gl_FragColor = vec4(air(c), 1.);` + k + "}"
	}));
	return y.frustumCulled = !1, y.renderOrder = -2, {
		m: y,
		u: h
	};
}
function de(t, n, r) {
	let i = Math.round((r ? 1500 : 4200) * (n.rain ?? 0)), a = L(), o = new Float32Array(i * 4);
	for (let e = 0; e < o.length; e++) o[e] = Math.random();
	a.setAttribute("at", new e(o, 4)), a.instanceCount = i;
	let c = new v(a, new s({
		uniforms: {
			...t,
			uTint: { value: new _(...n.rainTint ?? [
				.5,
				.52,
				.58
			]) },
			uInside: { value: 0 }
		},
		transparent: !0,
		side: 2,
		depthWrite: !1,
		blending: 1,
		vertexShader: "uniform float uTime, uSpeed, uGo, uInside; attribute vec4 at; varying float vA; varying vec2 vQ; void main() { vec3 box = vec3(26., 9., 18.), v = vec3(-uSpeed, -8.6 - at.w * 1.8, .7); vec3 o = cameraPosition + vec3(4., 0., 0.); vec3 p = at.xyz * box + v * vec3(0., uTime, uTime) - vec3(uGo, 0., 0.); p = mod(p - o + box * .5, box) + o - box * .5; vec3 dir = normalize(v); vec4 a = viewMatrix * vec4(p, 1.), b = viewMatrix * vec4(p - v * .020, 1.); vec2 s = normalize((b.xy / -b.z - a.xy / -a.z) + 1e-5); vec2 side = vec2(-s.y, s.x); vec4 q = mix(a, b, position.y * .5 + .5); q.xy += side * position.x * (.0022 + .0007 * -q.z); vA = smoothstep(.6, 2.2, -a.z) * smoothstep(13., 6., -a.z) * step(.05, p.y); vec3 c = abs(p - vec3(-.1, .75, 0.)); if (c.x < 2.4 && c.y < .85 && c.z < .95) vA = 0.; if (uInside > .5 && length(p - cameraPosition) < 2.) vA = 0.; vQ = position.xy; gl_Position = projectionMatrix * q; }",
		fragmentShader: "uniform vec3 uTint; varying float vA; varying vec2 vQ; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float a = (1. - vQ.x * vQ.x) * (1. - vQ.y * vQ.y * .8) * vA; if (a < .01) discard; gl_FragColor = vec4(uTint, a * .55);" + k + "}"
	}));
	return c.frustumCulled = !1, c.renderOrder = 9, c;
}
function et(t, n) {
	let r = L(), i = /* @__PURE__ */ new Float32Array(360);
	for (let e = 0; e < 90; e++) i.set([
		Math.random(),
		e % 4,
		Math.random(),
		Math.random()
	], e * 4);
	r.setAttribute("at", new e(i, 4)), r.instanceCount = 90;
	let a = new v(r, new s({
		uniforms: {
			...t,
			uTint: { value: new _(...n.rainTint ?? [
				.5,
				.52,
				.58
			]) }
		},
		transparent: !0,
		depthWrite: !1,
		vertexShader: "uniform float uTime, uSpeed; attribute vec4 at; varying vec2 vQ; varying float vA; void main() { float k = fract(at.x + uTime * (.9 + at.w * .5)), sp = uSpeed; float front = step(at.y, 1.5), side = mod(at.y, 2.) * 2. - 1.; vec3 p = vec3(mix(-1.55, 1.05, front) - k * (.5 + sp * .085) * mix(1., .55, front), .10 + k * (.10 + sp * .022) * (.6 + at.z * .8), side * (.80 + k * .28 * at.z)); vec4 q = viewMatrix * vec4(p, 1.); float s = .10 + k * (.22 + sp * .016); q.xy += position.xy * s; vQ = position.xy; vA = (1. - k) * smoothstep(0., .12, k) * smoothstep(4., 18., sp) * .075 * mix(1., .5, front); gl_Position = projectionMatrix * q; }",
		fragmentShader: "uniform vec3 uTint; varying vec2 vQ; varying float vA; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float r = dot(vQ, vQ); if (r > 1.) discard; gl_FragColor = vec4(uTint, (1. - r) * (1. - r) * vA * (.55 + .45 * hash(floor(vQ * 9.) + vA)));" + k + "}"
	}));
	return a.frustumCulled = !1, a.renderOrder = 7, a;
}
function tt(e, t, n, r) {
	let i = new f(4, 4, {
		type: c,
		minFilter: T,
		magFilter: g,
		generateMipmaps: !0
	}), a = new u(), o = new m();
	new m(), a.layers.set(2);
	let s = new w(), l = new w(), d = new w(), p = new h();
	return {
		rt: i,
		cam: a,
		M: o,
		scale: r ? .38 : .5,
		render(r) {
			e.getDrawingBufferSize(p);
			let c = Math.max(64, Math.round(p.x * this.scale)), u = Math.max(64, Math.round(p.y * this.scale));
			(i.width !== c || i.height !== u) && i.setSize(c, u), r.updateMatrixWorld(), s.setFromMatrixPosition(r.matrixWorld), l.set(0, 0, -1).transformDirection(r.matrixWorld), d.set(0, 1, 0).transformDirection(r.matrixWorld), s.y = -s.y, l.y = -l.y, d.y = -d.y, a.position.copy(s), a.up.copy(d), a.lookAt(l.add(s)), a.near = r.near, a.far = r.far, a.updateMatrixWorld(), a.projectionMatrix.copy(r.projectionMatrix), a.projectionMatrixInverse.copy(r.projectionMatrixInverse), o.copy(a.projectionMatrix).multiply(a.matrixWorldInverse);
			let f = e.toneMapping, m = t.background;
			e.toneMapping = 0, t.background = null, n.uClip.value = -.02, e.setRenderTarget(i), e.clear(), e.render(t, a), e.setRenderTarget(null), n.uClip.value = -99, e.toneMapping = f, t.background = m;
		},
		close() {
			i.dispose();
		}
	};
}
function nt(e, t, n, r) {
	let i = new f(1024, 1024, { depthTexture: new l(1024, 1024) }), a = new E(-4, 4, 2.6, -2.6, 1, 30), o = new w(...n), s = r.map((e) => e.visible), c = t.background;
	a.position.copy(o).multiplyScalar(14), a.lookAt(0, .4, 0), a.updateMatrixWorld();
	for (let e of r) e.visible = !1;
	return t.background = null, t.overrideMaterial = new S({ side: 2 }), e.setRenderTarget(i), e.clear(), e.render(t, a), e.setRenderTarget(null), t.overrideMaterial.dispose(), t.overrideMaterial = null, t.background = c, r.forEach((e, t) => {
		e.visible = s[t];
	}), {
		rt: i,
		m: new m().multiplyMatrices(a.projectionMatrix, a.matrixWorldInverse)
	};
}
function rt(e, n, r, i, a, o, s) {
	let l = a.L, u = new f(2048, 256, {
		type: c,
		minFilter: T,
		magFilter: g,
		generateMipmaps: !0,
		wrapS: t
	}), d = new E(-l / 2, l / 2, o, 0, .1, 60), p = e.toneMapping, m = n.background, h = i.uFog.value.x, v = r.sky.visible, y = e.getClearAlpha(), b = e.getClearColor(new _());
	d.layers.set(2), e.toneMapping = 0, n.background = null, i.uFog.value.x = 0, r.sky.visible = !1, i.uGo.value = 0;
	let x = r.walls.copies.map((e) => [e.position.x, e.visible]);
	r.walls.copies.forEach((e, t) => {
		e.position.x = (t - 1) * l, e.visible = !0;
	});
	for (let e of s) e.visible = !1;
	e.setClearColor(0, 0), e.setRenderTarget(u), e.clear(), e.autoClear = !1;
	for (let [t, r] of [[-1, 0], [1, 128]]) d.position.set(l / 2, 0, 0), d.lookAt(l / 2, 0, t * 10), d.updateMatrixWorld(), u.viewport.set(0, r, 2048, 128), u.scissor.set(0, r, 2048, 128), u.scissorTest = !0, e.setRenderTarget(u), e.render(n, d);
	e.setRenderTarget(null), e.autoClear = !0, u.scissorTest = !1, u.viewport.set(0, 0, 2048, 256), e.setClearColor(b, y), e.toneMapping = p, n.background = m, i.uFog.value.x = h, r.sky.visible = v;
	for (let e of s) e.visible = !0;
	return r.walls.copies.forEach((e, t) => {
		[e.position.x, e.visible] = x[t];
	}), u;
}
function it(e, t, n, r, i) {
	let a = new f(i ? 448 : 896, i ? 160 : 320, {
		type: c,
		minFilter: g,
		magFilter: g,
		samples: i ? 0 : 4
	}), o = new u(36, 2.8, .1, 1200), s = new m();
	return o.layers.enable(2), o.position.set(-2.5, 1.12, 0), o.lookAt(-30, .75, 0), o.updateMatrixWorld(), s.copy(o.projectionMatrix).multiply(o.matrixWorldInverse), {
		rt: a,
		M: s,
		render(n, i) {
			let s = e.toneMapping, c = t.background, l = n.map((e) => e.visible), u = i.uMirrorOn.value, d = r.walls.copies.map((e) => e.visible);
			n.forEach((e) => {
				e.visible = !1;
			}), i.uMirrorOn.value = 0, r.walls.copies.forEach((e) => {
				e.visible = e.position.x < 0;
			}), e.toneMapping = 0, t.background = null, e.setRenderTarget(a), e.clear(), e.render(t, o), e.setRenderTarget(null), e.toneMapping = s, t.background = c, i.uMirrorOn.value = u, n.forEach((e, t) => {
				e.visible = l[t];
			}), r.walls.copies.forEach((e, t) => {
				e.visible = d[t];
			});
		},
		close() {
			a.dispose();
		}
	};
}
function at(e, t, n) {
	let r = (e) => {
		let t = e.axis, n = new w(0, 0, -1).addScaledVector(t, t.z).normalize();
		return [
			e.node.position,
			n,
			new w().crossVectors(t, n)
		];
	}, [i, a, o] = r(n.Wiper1), [c, l, u] = r(n.Wiper2), d = new v(t.geometry, new s({
		uniforms: {
			...e,
			uWipe: { value: 0 },
			p1: { value: i },
			a1: { value: a },
			b1: { value: o },
			p2: { value: c },
			a2: { value: l },
			b2: { value: u },
			uWorld: { value: null }
		},
		transparent: !0,
		depthWrite: !1,
		side: 2,
		vertexShader: "varying vec3 vG; varying vec3 vP; varying float vFar; varying vec4 vS; void main() { vec4 w = modelMatrix * vec4(position, 1.); vG = vP = w.xyz; vec4 q = viewMatrix * w; vFar = 1.; gl_Position = vS = projectionMatrix * q; }",
		fragmentShader: `${M} uniform float uWipe; uniform sampler2D uWorld; varying vec4 vS; uniform vec3 p1, a1, b1, p2, a2, b2; varying vec3 vG;
      float dry(vec3 p, vec3 a, vec3 b, float r0, float r1, float reach) { vec3 d = vG - p; float x = dot(d, a), y = dot(d, b), r = length(vec2(x, y)), f = atan(y, x) / reach; if (r < r0 || r > r1 || f < 0. || f > 1.) return 9.; float w = acos(1. - 2. * f) * .15915494; float s1 = uWipe - w, s2 = uWipe - 1. + w; s1 = s1 < 0. ? s1 + 1. : s1; s2 = s2 < 0. ? s2 + 1. : s2; return min(s1, s2); }
      vec4 layer(vec2 q, float size, float since, float seed) { vec2 g = q / size, c = floor(g); float h = hash(c + seed), k = hash(c * 1.7 + seed + 3.), born = h * 1.4; if (since < born * .9 || k < .55) return vec4(0.); vec2 o = vec2(hash(c + 7. + seed), hash(c + 13. + seed)) * .5 - .25, d = g - c - .5 - o; float r = mix(.12, .34, k * k), l = length(d * vec2(1., .82)) / r; if (l > 1.) return vec4(0.); return vec4(d / r, l, 1.); }
      void main() { float since = min(dry(p1, a1, b1, .10, .605, 1.5), dry(p2, a2, b2, .10, .505, 1.4)); vec2 q = vec2(vG.z, vG.y * 1.75); vec4 d = layer(q, .0105, since, 0.); if (d.w == 0.) d = layer(q + .37, .0056, since, 5.); if (d.w == 0.) d = layer(q + .11, .021, since * .55, 9.); if (d.w == 0.) { float film = smoothstep(.07, .0, since) * .16; if (film < .004) discard; gl_FragColor = vec4(textureLod(uWorld, vec2(vS.x / vS.w * .5 + .5, .3), 6.).rgb, film); } else { float z = sqrt(max(0., 1. - d.z * d.z)); vec2 o = d.xy * vec2(-.30, .34) * (1.1 - .5 * z); vec3 c = textureLod(uWorld, clamp(vec2(vS.x / vS.w * .5 + .5, .47) + o, .01, .99), 3.4).rgb, up = textureLod(uWorld, vec2(vS.x / vS.w * .5 + .5, .25), 7.).rgb; c = mix(c, up * .55, smoothstep(.05, .75, d.y)) * mix(.62, 1.12, z); c += up * smoothstep(.26, .06, length(d.xy - vec2(-.28, .40))) * .8; gl_FragColor = vec4(c, smoothstep(1., .70, d.z) * .78); } ` + k + "}"
	}));
	return d.renderOrder = 6, d.frustumCulled = !1, d;
}
function ot(t, n) {
	let r = L();
	r.setAttribute("at", new e(new Float32Array([
		[
			2.02,
			.665,
			.66,
			1
		],
		[
			2.02,
			.665,
			-.66,
			1
		],
		[
			-2.24,
			.87,
			.62,
			-1
		],
		[
			-2.24,
			.87,
			-.62,
			-1
		]
	].flat()), 4)), r.instanceCount = 4;
	let i = new v(r, new s({
		uniforms: {
			...t,
			uOn: { value: 0 },
			uMuch: { value: n.night ?? 0 }
		},
		transparent: !0,
		depthWrite: !1,
		blending: 2,
		vertexShader: "attribute vec4 at; varying vec2 vQ; varying float vF, vK; void main() { vec3 d = normalize(cameraPosition - at.xyz); vF = step(0., at.w); vK = smoothstep(.15, .95, d.x * at.w); vec4 q = viewMatrix * vec4(at.xyz, 1.); vQ = position.xy; q.xy += position.xy * mix(.42, 1.15, vF) * (.4 + .6 * vK); q.z += .30; gl_Position = projectionMatrix * q; }",
		fragmentShader: "uniform float uOn, uMuch; varying vec2 vQ; varying float vF, vK; float hash(vec2 p) { return fract(sin(dot(p, vec2(12.9, 78.2))) * 43758.5); } void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 60.) * mix(.25, 1.2, vF) + pow(1. - r, 4.) * mix(.14, .20, vF); gl_FragColor = vec4(mix(vec3(1., .05, .03), vec3(1., .97, .92), vF) * a * vK * uOn * uMuch, 1.);" + k + "}"
	}));
	return i.frustumCulled = !1, i.renderOrder = 8, i.layers.enable(2), i;
}
// site3d/drive/traffic.js
var z = [
	[
		.62,
		.62,
		.6
	],
	[
		.42,
		.43,
		.45
	],
	[
		.03,
		.03,
		.035
	],
	[
		.4,
		.03,
		.03
	],
	[
		.05,
		.1,
		.24
	],
	[
		.16,
		.17,
		.18
	],
	[
		.5,
		.47,
		.4
	],
	[
		.6,
		.6,
		.62
	],
	[
		.2,
		.05,
		.03
	],
	[
		.08,
		.16,
		.12
	]
], B = [
	[
		.55,
		.06,
		.05
	],
	[
		.04,
		.22,
		.42
	],
	[
		.05,
		.3,
		.16
	]
], V = [
	[
		.62,
		.3,
		.03
	],
	[
		.05,
		.2,
		.42
	],
	[
		.45,
		.06,
		.04
	]
], st = {
	saloon: [[
		2.18,
		.62,
		.66
	], [
		-2.2,
		.66,
		.86
	]],
	estate: [[
		2.18,
		.62,
		.66
	], [
		-2.05,
		.66,
		.95
	]],
	rickshaw: [[
		1.26,
		.05,
		.72
	], [
		-1.27,
		.5,
		.79
	]],
	lorry: [[
		3.88,
		.88,
		1.04
	], [
		-3.98,
		.93,
		.85
	]],
	bus: [[
		5.46,
		.92,
		.72
	], [
		-5.46,
		1.02,
		1
	]]
}, H = {
	saloon: 4.6,
	estate: 4.5,
	rickshaw: 2.6,
	lorry: 8,
	bus: 11
};
function ct(t, r, i, o, c, l) {
	let u = new a(), f = [], p = c.span ?? 470, m = -120, h = ((e) => () => (e = e * 16807 % 0x7fffffff) / 0x7fffffff)(73);
	for (let [e, t, n, r, i, a] of o) {
		let o = h() * 40, s = p / r;
		for (let c = 0; c < r; c++) {
			let r = i[Math.floor(h() * i.length)];
			f.push({
				kind: r,
				y: -e,
				way: t,
				speed: n,
				x: a || o + h() * s * .45,
				lead: a,
				tint: (r === "bus" ? B : r === "lorry" ? V : z)[Math.floor(h() * 9) % (r === "bus" || r === "lorry" ? 3 : 10)],
				n: h()
			}), o += s;
		}
	}
	let g = {
		...t,
		uGlow: { value: c.night ?? 0 },
		uAmb: { value: new _(...c.ambient ?? [
			.4,
			.4,
			.4
		]) },
		uSunD: { value: c.sun ? {
			x: c.sun.dir[0],
			y: c.sun.dir[1],
			z: c.sun.dir[2]
		} : {
			x: 0,
			y: 1,
			z: 0
		} },
		uSunC: { value: new _(...c.sunOn ?? [
			0,
			0,
			0
		]) },
		uWet: { value: c.wet ?? 0 }
	}, y = "vec3 put(vec3 p, vec4 at) { p.xz *= at.w; float s = 2. * uBend.x * clamp(at.x, -260., 260.); p = vec3(p.x - p.z * s, p.y, p.z + p.x * s); return bent(vec3(at.x, 0., at.z)) + p; }", b = new s({
		uniforms: g,
		defines: r ? { SKY: "" } : {},
		vertexShader: `${A} ${y} attribute vec4 color, at; attribute vec3 tint; varying vec4 vC; varying vec3 vN, vT; varying float vH; void main() { vC = vec4(color.rgb * color.rgb, color.a * 8.); vT = tint; vec3 n = normal; n.xz *= at.w; vN = n; vec3 p = put(position, at); vH = position.y; vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: `${M} uniform vec3 uAmb, uSunC, uSunD; uniform float uGlow, uClip; varying vec4 vC; varying vec3 vN, vT; varying float vH; void main() { if (vP.y < uClip) discard; float k = floor(vC.a + .5); vec3 N = normalize(vN), V = normalize(cameraPosition - vP), a = k == 1. ? vT : vC.rgb, sky = skyAt(normalize(vec3(N.x, abs(N.y) * .8 + .15, N.z)), 6.);
      float up = N.y * .5 + .5, low = smoothstep(.05, .9, vH); vec3 c = a * (mix(uAmb, sky, float(${+!!r}) * .5) * mix(.25, 1., up) * mix(.45, 1., low) + uSunC * max(dot(N, uSunD), 0.)); vec3 R = reflect(-V, N); float f = pow(1. - max(dot(N, V), 0.), 5.);
      if (k == 1. || k == 2. || k == 3.) c += skyAt(normalize(vec3(R.x, abs(R.y) + .02, R.z)), 2.) * (k == 3. ? a * .7 : vec3((k == 2. ? .06 : .04) + .8 * f)) * mix(.3, 1., low);
      if (k == 4.) c = mix(a * .5 * sky + .1, a * 7., uGlow); if (k == 5.) c = a * mix(.16, 2.6, uGlow); if (k == 6.) c = mix(vec3(.03), a * .9, uGlow); gl_FragColor = vec4(air(c), 1.);` + k + "}"
	}), x = [];
	i.scene.updateMatrixWorld(!0), i.scene.traverse((t) => {
		let r = t.isMesh && t.material.name;
		if (!r) return;
		let i = f.filter((e) => e.kind === r);
		if (!i.length) return;
		let a = t.geometry.clone();
		for (let e of ["position", "normal"]) {
			let t = a.attributes[e], n = new Float32Array(t.count * 3);
			for (let e = 0; e < t.count; e++) n.set([
				t.getX(e),
				t.getY(e),
				t.getZ(e)
			], e * 3);
			a.setAttribute(e, new C(n, 3));
		}
		a.applyMatrix4(t.matrixWorld);
		let o = new d();
		o.index = a.index;
		for (let e of [
			"position",
			"normal",
			"color"
		]) o.setAttribute(e, a.attributes[e]);
		let s = new e(new Float32Array(i.length * 4), 4).setUsage(n);
		o.setAttribute("at", s), o.setAttribute("tint", new e(new Float32Array(i.flatMap((e) => e.tint)), 3)), o.instanceCount = i.length;
		let c = new v(o, b);
		c.frustumCulled = !1, c.layers.enable(l), u.add(c), x.push([s, i]);
	});
	let S = () => {
		let e = new d();
		return e.setAttribute("position", new C(new Float32Array([
			-1,
			-1,
			0,
			1,
			-1,
			0,
			1,
			1,
			0,
			-1,
			1,
			0
		]), 3)), e.setIndex([
			0,
			1,
			2,
			0,
			2,
			3
		]), e;
	}, w = S(), T = new e(new Float32Array(f.length * 4), 4).setUsage(n);
	w.setAttribute("at", T), w.setAttribute("len", new e(new Float32Array(f.map((e) => H[e.kind])), 1)), w.instanceCount = f.length;
	let E = new v(w, new s({
		uniforms: g,
		transparent: !0,
		depthWrite: !1,
		vertexShader: `${A} ${y} attribute vec4 at; attribute float len; varying vec2 vQ; void main() { vQ = position.xy; vec3 p = put(vec3(position.x * (len * .5 + .55), .012, -position.y * 1.35), at); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); gl_Position = projectionMatrix * q; }`,
		fragmentShader: "varying vec2 vQ; varying float vFar; void main() { vec2 d = smoothstep(vec2(1.), vec2(.35), abs(vQ)); gl_FragColor = vec4(0., 0., 0., d.x * d.y * .72 * smoothstep(260., 60., vFar)); }"
	}));
	E.frustumCulled = !1, E.renderOrder = 1, u.add(E);
	let ee = c.night ?? 0, D;
	if (ee > .05) {
		let t = S(), i = f.length * 4, a = [], o = [];
		for (let e of f) for (let [t, [n, r, i]] of st[e.kind].entries()) for (let e of [-1, 1]) a.push(n, i, r * e, t ? .55 : 1.25), o.push(...t ? [
			.85,
			.04,
			.02
		] : [
			1,
			.93,
			.78
		]);
		D = new e(new Float32Array(i * 4), 4).setUsage(n), t.setAttribute("at", D), t.setAttribute("off", new e(new Float32Array(a), 4)), t.setAttribute("tint", new e(new Float32Array(o), 3)), t.instanceCount = i;
		let c = new v(t, new s({
			uniforms: g,
			defines: r ? { SKY: "" } : {},
			transparent: !0,
			depthWrite: !1,
			blending: 2,
			vertexShader: `${A} ${y} attribute vec4 at, off; attribute vec3 tint; varying vec2 vQ; varying vec3 vC; void main() { vec3 p = put(off.xyz, at); vP = p; vec4 q = viewMatrix * vec4(p, 1.); vFar = length(q.xyz); vec3 d = normalize(cameraPosition - p); float face = d.x * at.w * sign(off.x), front = step(0., off.x); float k = smoothstep(.0, mix(.5, .85, front), face); vC = tint * k; vQ = position.xy; float s = off.w * (.35 + vFar * .010) * k; q.xy += position.xy * s; q.z += .15; gl_Position = projectionMatrix * q; }`,
			fragmentShader: `${M} uniform float uGlow, uWet; varying vec2 vQ; varying vec3 vC; void main() { float r = length(vQ); if (r > 1.) discard; float a = exp(-r * r * 30.) * 2.4 + pow(1. - r, 3.) * mix(.10, .30, uWet); gl_FragColor = vec4(vC * a * uGlow * exp(-pow(max(0., vFar - uFog.y) * uFog.x, 1.25) * .5), 1.);` + k + "}"
		}));
		c.frustumCulled = !1, c.renderOrder = 8, c.layers.enable(l), u.add(c);
	}
	let O = 0;
	return {
		group: u,
		all: f,
		step(e, t) {
			O += e;
			for (let n of f) n.lead ? n.x += (n.lead + 7 * Math.sin(O * .11 + n.n * 6) - n.x) * (1 - Math.exp(-.5 * e)) : (n.x += (n.way * n.speed - t) * e, n.x = ((n.x - m) % p + p) % p + m);
			for (let [e, t] of x) t.forEach((t, n) => e.setXYZW(n, t.x, 0, t.y + Math.sin(O * .4 + t.n * 9) * .08, t.way)), e.needsUpdate = !0;
			f.forEach((e, t) => {
				if (T.setXYZW(t, e.x, 0, e.y + Math.sin(O * .4 + e.n * 9) * .08, e.way), D) for (let n = 0; n < 4; n++) D.setXYZW(t * 4 + n, e.x, 0, e.y + Math.sin(O * .4 + e.n * 9) * .08, e.way);
			}), T.needsUpdate = !0, D && (D.needsUpdate = !0);
		},
		close() {
			u.traverse((e) => {
				e.geometry?.dispose(), e.material?.dispose();
			});
		}
	};
}
// site3d/drive/sound.js
var U = (e, t, n) => {
	let r = e.createBuffer(2, e.sampleRate * t, e.sampleRate);
	for (let t = 0; t < 2; t++) n(r.getChannelData(t), e.sampleRate);
	return r;
}, lt = (e, t) => {
	for (let n = 0; n < t; n++) {
		let r = n / t;
		e[n] = e[n] * r + e[e.length - t + n] * (1 - r);
	}
};
function ut(e, t) {
	let n = new (window.AudioContext ?? window.webkitAudioContext)(), r = n.createGain(), i = n.createDynamicsCompressor();
	r.gain.value = 0, r.connect(i).connect(n.destination);
	let a = n.createBiquadFilter();
	a.type = "lowpass", a.frequency.value = 14e3, a.connect(r);
	let o = U(n, 4, (e) => {
		for (let t = 0; t < e.length; t++) e[t] = Math.random() * 2 - 1;
		lt(e, 4e3);
	}), s = U(n, 6, (e) => {
		let t = 0;
		for (let n = 0; n < e.length; n++) t = (t + .02 * (Math.random() * 2 - 1)) / 1.02, e[n] = t * 3.5;
		lt(e, 9e3);
	}), c = U(n, 5, (e, t) => {
		for (let n = 0; n < 5200; n++) {
			let n = Math.floor(Math.random() * (e.length - 900)), r = 900 + Math.random() * 5200, i = Math.random() ** 3 * .5, a = 60 + Math.random() * 500;
			for (let o = 0; o < a; o++) e[n + o] += Math.sin(o / t * r * 6.283) * i * Math.exp(-o / a * 6);
		}
	}), l = U(n, 5, (e, t) => {
		for (let n = 0; n < 1500; n++) {
			let n = Math.floor(Math.random() * (e.length - 2600)), r = 130 + Math.random() * 420, i = Math.random() ** 2.5 * .7, a = 500 + Math.random() * 1600;
			for (let o = 0; o < a; o++) e[n + o] += (Math.sin(o / t * r * 6.283) * .8 + (Math.random() - .5) * .7 * Math.exp(-o / 90)) * i * Math.exp(-o / a * 7);
		}
	}), u = (e, t, r, i, o = a) => {
		let s = n.createBufferSource(), c = n.createBiquadFilter(), l = n.createGain();
		return s.buffer = e, s.loop = !0, c.type = t, c.frequency.value = r, c.Q.value = i, l.gain.value = 0, s.connect(c).connect(l).connect(o), s.start(0, Math.random() * 3), {
			g: l.gain,
			f: c.frequency,
			s
		};
	}, d = /* @__PURE__ */ new Float32Array(40), f = /* @__PURE__ */ new Float32Array(40);
	for (let e = 1; e < 40; e++) {
		let t = e % 3 == 0;
		f[e] = (t ? 1 / (e / 3) ** .95 : .16 / e ** .7) * (.8 + .4 * Math.abs(Math.sin(e * 7.1))), d[e] = f[e] * Math.sin(e * 3.3) * .5;
	}
	let p = n.createPeriodicWave(d, f), m = n.createBiquadFilter(), h = n.createGain(), g = n.createBiquadFilter(), _ = [0, 5].map((e) => {
		let t = n.createOscillator();
		return t.setPeriodicWave(p), t.frequency.value = 7, t.detune.value = e, t.connect(m), t.start(), t;
	});
	m.type = "lowpass", m.frequency.value = 400, m.Q.value = .7, g.type = "peaking", g.frequency.value = 95, g.gain.value = 7, g.Q.value = 1.1, h.gain.value = 0, m.connect(g).connect(h).connect(r);
	let v = u(o, "bandpass", 420, 1.2, r), y = {
		tyre: u(s, "lowpass", 420, .5),
		hiss: u(o, "highpass", 2600, .4),
		wind: u(s, "bandpass", 480, .6),
		rain: u(o, "bandpass", 5200, .35),
		drops: u(c, "highpass", 700, .3),
		roof: u(l, "lowpass", 1600, .4, r),
		city: u(s, "bandpass", 210, .5),
		sea: u(o, "lowpass", 700, .3)
	}, b = !1, x = 0, S = 4, C = () => {
		if (!b || e !== "city") return;
		let t = n.createGain(), r = n.createStereoPanner(), i = n.currentTime, o = [
			392,
			440,
			520,
			610
		][Math.floor(Math.random() * 4)], s = .012 + Math.random() * .022;
		r.pan.value = Math.random() * 1.6 - .8, t.gain.value = 0, t.connect(r).connect(a);
		let c = [o, o * 1.26].map((e) => {
			let r = n.createOscillator();
			return r.type = "sawtooth", r.frequency.value = e, r.connect(t), r.start(i), r;
		}), l = i + .02;
		for (let e = 0; e < 1 + Math.floor(Math.random() * 3); e++) {
			let e = .09 + Math.random() * .22;
			t.gain.setValueAtTime(0, l), t.gain.linearRampToValueAtTime(s, l + .012), t.gain.setValueAtTime(s, l + e), t.gain.linearRampToValueAtTime(0, l + e + .03), l += e + .1;
		}
		c.forEach((e) => e.stop(l + .1));
	}, w = (e, t, r = .12) => e.setTargetAtTime(t, n.currentTime, r);
	return {
		get on() {
			return b;
		},
		async set(e) {
			b = e, e && await n.resume(), w(r.gain, e ? .85 : 0, .25);
		},
		step(e, { rpm: n, load: r, speed: i, inside: o }) {
			if (!b) return;
			x += e;
			let s = n / 120, c = Math.min(1, i / 28), l = +!!o;
			for (let e of _) w(e.frequency, s * (1 + .003 * Math.sin(x * 9)), .05);
			w(m.frequency, 240 + n * .16 + r * 900 - l * 120, .1), w(h.gain, (.085 + .11 * r + 18e-6 * n) * (l ? .8 : 1), .1), w(v.g, r * .05 * (l ? .5 : 1)), w(v.f, 260 + n * .12), w(a.frequency, l ? 1500 : 14e3, .2);
			let u = +!!t.rain;
			w(y.tyre.g, c * (l ? .75 : .42)), w(y.tyre.f, 160 + c * 420), w(y.hiss.g, u * c * .055 * (l ? .5 : 1)), w(y.wind.g, c * c * (.5 + (t.wind ?? 0) * .5) + (t.wind ?? 0) * .1 * (1 + .6 * Math.sin(x * .5))), w(y.wind.f, 300 + c * 520), w(y.rain.g, (t.rain ?? 0) * .04), w(y.drops.g, (t.rain ?? 0) * (l ? .1 : .2)), w(y.roof.g, (t.rain ?? 0) * l * .34), w(y.city.g, (t.city ?? 0) * .5);
			let d = .5 + .5 * Math.sin(x * .55) * Math.sin(x * .23 + 1);
			w(y.sea.g, (t.sea ?? 0) * (.03 + .1 * d * d), .4), w(y.sea.f, 500 + 900 * d, .4), x > S && (S = x + 3 + Math.random() * 7, C());
		},
		close() {
			w(r.gain, 0, .06), setTimeout(() => n.close(), 350);
		}
	};
}
// site3d/drive/drive.js
var dt = [
	4.15,
	2.37,
	1.56,
	1.16,
	.86,
	.69
].map((e) => e * 3.87 / (2 * Math.PI * .316) * 60), W = b.damp, en = b.clamp;
async function tn(e, t) {
	let n = await createImageBitmap(await (await fetch(e)).blob()), r = new OffscreenCanvas(256, n.height).getContext("2d", { willReadFrequently: !0 });
	r.drawImage(n, 0, 0, 256, n.height);
	let [i, a] = t.road, o = (e) => (1 - (e - i) / (a - i)) * n.height, s = Math.round(o(1)), c = Math.max(1, Math.round(o(-1)) - s), l = r.getImageData(0, s, 256, c).data, u = /* @__PURE__ */ new Float32Array(256);
	for (let e = 0; e < 256; e++) {
		let t = 0;
		for (let n = 0; n < c; n++) {
			let r = (n * 256 + e) * 4;
			t += l[r] ** 2 + l[r + 1] ** 2 + l[r + 2] ** 2;
		}
		u[e] = t;
	}
	let d = u.reduce((e, t) => e + t, 0) / 256 || 1;
	return (e) => {
		let n = e / t.L % 1 * 256, r = Math.floor(n), i = n - r;
		return (u[r % 256] * (1 - i) + u[(r + 1) % 256] * i) / d;
	};
}
async function nn(e, n, { onProgress: r = () => {} } = {}) {
	let i = ne[n], { gl: a, scene: o, cam: s, ctl: c, eye: l, body: u, parts: d, hinges: f, wheels: p, PASS: m, lite: h, base: g, pm: _ } = e, v = (e) => `${g}world/${e}?v=2`, y = 0, b = (e) => e.then((e) => (r(++y / 6), e)), [x, S, C, E, k, A, j, M] = await Promise.all([
		b(fetch(v(n + ".json")).then((e) => e.json())),
		b(new D().setMeshoptDecoder(O).loadAsync(v(n + ".glb"))),
		b(F(v(n + "-sheet.webp"), {
			color: !0,
			flip: !1,
			aniso: h ? 4 : 12
		})),
		F(v(n + "-road.webp"), { repeat: !0 }),
		b(F(v("tar.webp"), {
			color: !0,
			repeat: "both",
			aniso: h ? 6 : 16
		})),
		b(F(v("tar-n.webp"), {
			repeat: "both",
			aniso: 4
		})),
		i.sky ? b(new ee().loadAsync(v(i.sky + ".hdr"))) : null,
		i.lanesUsed ? new D().setMeshoptDecoder(O).loadAsync(v("traffic.glb")) : null
	]), [N, te] = await Promise.all([tn(v(n + "-road.webp"), x), Promise.all(Object.entries(x.plants ?? {}).filter(([e, t]) => t.length && x.trees[e]).map(async ([e, t]) => [
		e,
		t,
		await F(v(`${n}-${e}.webp`), { aniso: 4 })
	]))]);
	j && (j.mapping = 300, j.wrapS = t, j.generateMipmaps = !0, j.minFilter = T, j.needsUpdate = !0);
	let P = re(i, j), I = !!j, L = {
		sky: ie(P, I, i.ridge),
		walls: ae(P, I, S, C, x),
		road: ue(P, I, i, x, E, {
			color: k,
			normal: A
		})
	}, R = [L.road.m];
	o.add(L.sky, L.walls.g, L.road.m);
	let z = [];
	for (let [e, t, n] of te) {
		let r = [];
		for (let e = 0; e < 3; e++) for (let n of t) r.push([n[0] + e * x.L, ...n.slice(1)]);
		let a = le(P, I, r, {
			...x.trees[e],
			wind: i.wind?.[e] ?? 1
		}, n, x.L * 3, -x.L - 34);
		o.add(a), z.push(a);
	}
	if (x.mist?.length) {
		let e = oe(P, I, x.mist, x.L);
		o.add(e), z.push(e);
	}
	if (i.sea) {
		let e = se(P, I, i.sea, i.sun);
		o.add(e), z.push(e), R.push(e);
	}
	if (x.glow.length) {
		let e = ce(P, I, x, i.glow ?? 1);
		o.add(e), z.push(e);
	}
	if (i.rain) for (let e of [de(P, i, h), et(P, i)]) o.add(e), z.push(e), R.push(e);
	let B = M ? ct(P, I, M, h ? i.lanesUsed.map((e) => [
		...e.slice(0, 3),
		Math.ceil(e[3] * .6),
		...e.slice(4)
	]) : i.lanesUsed, i, 2) : null;
	B && o.add(B.group);
	let V = {
		env: o.environment,
		bg: o.background,
		exp: a.toneMappingExposure,
		turn: o.environmentRotation.y,
		speed: e.want.speed,
		near: s.near,
		far: s.far,
		max: c.maxDistance
	};
	e.floor.visible = !1, e.road.visible = !1, o.background = null, a.toneMappingExposure = i.exposure, o.environmentRotation.set(0, 0, 0), s.far = 1200, B && (B.group.visible = !1), u.visible = !1, e.shadow.visible = !1;
	for (let e of Object.values(d)) e[0].visible = !1;
	for (let e of R) e.visible = e === L.road.m || !!e.material.uniforms.uDeep;
	P.uFog.value.w = 4e4, L.walls.move(0, s), L.walls.copies.forEach((e) => {
		e.visible = !0;
	});
	let st = _.fromScene(o, 0, .1, 1200, {
		size: 256,
		position: new w(0, 1.1, 0)
	});
	for (let e of R) e.visible = !0;
	u.visible = !0, e.shadow.visible = !0;
	for (let e of Object.values(d)) e[0].visible = !0;
	P.uFog.value.w = i.skyMax ?? 60, o.environment = st.texture, o.environmentIntensity = i.env ?? 1;
	let H = i.wet ? tt(a, o, P, h) : null;
	H && (L.road.u.uMirror.value = H.rt.texture, L.road.u.uMirrorM.value = H.M, L.road.u.uMirrorOn.value = 1);
	let U = null;
	i.sun && (U = nt(a, o, i.sun.dir, [
		L.sky,
		L.walls.g,
		L.road.m,
		...z,
		e.shadow,
		e.floor,
		...B ? [B.group] : []
	]), L.road.u.uShade.value = U.rt.depthTexture, L.road.u.uShadeM.value.copy(U.m));
	let lt = null;
	i.strip && (lt = rt(a, o, {
		sky: L.sky,
		walls: L.walls
	}, P, x, i.strip.high, R), m.uStrip.value = lt.texture, m.uStripBox.value.set(x.L, i.strip.high, -i.strip.left, i.strip.right), m.uLampRow.value.set(...i.lampRow ?? [
		8,
		32,
		0,
		0
	]), m.uLampTint.value.set(...i.lampTint ?? [
		0,
		0,
		0
	]), m.uPass.value = 1), B && (B.group.visible = !0), e.want.speed = i.speeds[2], e.want.lamps = i.head ?? 0, e.now.speed < 1 && (e.now.speed = i.speeds[1] * .6);
	let nn = 0, rn = 1, G = 40, K = 0, q = 0, J = "follow", an = !0, on = 0, sn = 0, cn = 0, Y = !1, ln = new w(), un = new w(), dn = {
		follow: i.follow,
		side: {
			at: [
				.4,
				.92,
				6.3
			],
			to: [
				.1,
				.72,
				0
			],
			fov: 38
		},
		front: {
			at: [
				6.4,
				1.05,
				2.3
			],
			to: [
				-.3,
				.74,
				-.1
			],
			fov: 36
		}
	}, er = (e) => (Math.sin(e / i.bendAt) + .55 * Math.sin(e / i.bendAt * 2.3 + 1.7)) * .62 * i.bend, tr = (e) => Math.sin(e / (i.bendAt * 1.6) + .8) * i.hill, nr = (e) => {
		let t = dn[J], n = Math.max(1, 1.02 / s.aspect), r = J === "side" ? n * .92 : 1 + (n - 1) * .52;
		ln.set(...t.at).sub(un.set(...t.to)).multiplyScalar(r).add(un), ln.z += -q * 900 * (J === "follow"), ln.y += Math.sin(K * .7) * .012;
		let i = t.fov * (1 + (n - 1) * .3);
		if (e) s.position.copy(ln), c.target.copy(un), s.fov = i;
		else {
			let e = 1 - Math.exp(-2.6 * rr(cn));
			s.position.lerp(ln, e), c.target.lerp(un, e), s.fov += (i - s.fov) * e;
		}
		s.updateProjectionMatrix();
	}, rr = (e) => e, ir = () => {
		Y || (an = !1);
	};
	c.addEventListener("start", ir), Object.assign(c, {
		minDistance: 2.6,
		maxDistance: 12,
		maxPolarAngle: 1.56,
		minPolarAngle: .5
	}), l.jump("outside"), nr(!0), c.update();
	let X = {
		worst: 0,
		good: 0,
		level: 0
	}, ar = it(a, o, P, L, h);
	m.uBack.value = ar.rt.texture, m.uBackM.value.copy(ar.M);
	let or = 0, Z = null, sr = ot(P, i);
	o.add(sr), z.push(sr);
	let cr = z.filter((e) => e.renderOrder === 7), Q = 0, lr = 900, ur = 0, dr = 0, $ = null, ei = 0, ti = {
		place: i,
		name: n,
		get gear() {
			return Q + 1;
		},
		get rpm() {
			return lr;
		},
		get sound() {
			return !!$?.on;
		},
		async listen(e) {
			return e && ($ ??= ut(n, i.sound ?? {})), await $?.set(e), !!$?.on;
		},
		get speed() {
			return e.now.speed * 3.6;
		},
		get view() {
			return J;
		},
		get level() {
			return X.level;
		},
		get go() {
			return G;
		},
		async look(t) {
			if (t === "driver") {
				await Promise.all([e.fetchKit("cabin"), e.fetchKit("bay")]), Y = !0, J = t, l.jump("driver");
				return;
			}
			let n = Y;
			Y = !1, J = t, an = !0, n && (l.jump("outside"), Object.assign(c, {
				minDistance: 2.6,
				maxDistance: 12,
				maxPolarAngle: 1.56,
				minPolarAngle: .5,
				rotateSpeed: .7,
				enabled: !0
			}), nr(!0));
		},
		pace(t) {
			let n = i.speeds.reduce((t, n, r) => Math.abs(n - e.want.speed) < Math.abs(i.speeds[t] - e.want.speed) ? r : t, 0);
			return e.want.speed = i.speeds[en(n + t, 0, i.speeds.length - 1)], [e.want.speed > i.speeds[0], e.want.speed < i.speeds.at(-1)];
		},
		step(t, n) {
			let r = e.now.speed;
			K += t;
			{
				let e = t ? (r - ur) / t : 0;
				ur = r, dr = W(dr, en(e / 2 + r * .008, 0, 1), 4, t), ei -= t;
				let n = r * dt[Q];
				ei < 0 && (Q < 5 && n > (e > .4 ? 2500 : 1900) ? (Q++, ei = .7) : Q > 0 && n < 1180 && (Q--, ei = .35)), lr = W(lr, Math.max(850 + dr * 300, r * dt[Q]), 7, t), $?.step(t, {
					rpm: lr,
					load: dr,
					speed: r,
					inside: l.inside
				}), u.rotation.z = W(u.rotation.z, en(e, -3, 3) * .0036, 3, t);
			}
			G += r * t, q = W(q, er(G), 2, t), P.uGo.value = G % (x.L * 3), P.uTime.value = K % 3600, P.uRun.value = G % 2e4, nn += 2 * q * r * t * (i.ridge?.turn ?? 0), P.uTurned.value = nn, rn = W(rn, N(G), 9, t), o.environmentIntensity = (i.env ?? 1) * (1 + (i.pulse ?? .5) * (rn - 1)), P.uSpeed.value = r, P.uBend.value.set(q, tr(G)), m.uGoS.value = G % x.L, L.walls.move(G % (x.L * 3), s), B?.step(t, r), sr.material.uniforms.uOn.value = l.inside ? 0 : e.now.lamps, L.road.u.uHead.value = e.now.lamps * (i.headPower ?? 1), L.road.u.uTail.value = e.now.lamps * (i.tail ?? 1);
			let a = Math.atan(5.302 * q) * 1.6 + Math.sin(K * .9) * .0016 * Math.min(1, r / 6);
			for (let e of ["FR", "FL"]) d[e][0].rotation.y = -a;
			if (f.Steer) {
				let t = f.Steer;
				t.now = a * 13, e.turn("Steer");
			}
			if (on = W(on, q * r * r * .1, 2, t), u.rotation.x = -on + Math.sin(K * 5.1) * 7e-4 * Math.min(1, r / 8), u.rotation.z += Math.sin(K * 3.7) * 8e-5 * Math.min(1, r / 8), f.Wiper1 && i.rain) {
				sn = (sn + t * .62) % 1;
				let n = .5 - .5 * Math.cos(sn * 2 * Math.PI);
				f.Wiper1.now = n * 1.45, f.Wiper2.now = n * 1.35, e.turn("Wiper1"), e.turn("Wiper2");
			}
			if (l.inside && i.rain && !Z && f.Wiper1) {
				let e;
				u.traverse((t) => {
					t.isMesh && /Windscreen_Clear/.test(t.name || t.parent.name) && (e = t);
				}), e && (Z = at(P, e, f), H && (Z.material.uniforms.uWorld.value = H.rt.texture), e.add(Z), z.push(Z));
			}
			Z && (Z.visible = l.inside, Z.material.uniforms.uWipe.value = sn), cn = t, !Y && an && !l.busy && nr(!1);
			for (let e of z) e.material.uniforms.uInside && (e.material.uniforms.uInside.value = +!!l.inside);
			let c = e.kit();
			if (c && i.sweep) {
				let [e, t] = i.sweep, n = ((t - G) % e + e) % e, r = n > e / 2 ? n - e : n;
				c.U.uSweep.value.set(r + .2, .42, i.lampAt ?? 0, .55), c.U.uSweepColor.value.setRGB(1, .7, .42);
			}
			let p = Y && or++ % (h ? 3 : 2) == 0;
			H && !p && H.render(s), m.uBackOn.value = +!!Y, p && ar.render(Z ? [...cr, Z] : cr, L.road.u);
			let g = document.hidden ? 0 : t * 1e3;
			if (g > 21 ? (X.worst += g, X.good = 0) : (X.good += g, X.good > 1200 && (X.worst = 0)), X.worst > 1100 && X.level < 4) {
				if (X.level++, X.worst = 0, X.level === 1) for (let t of e.outer) t.layers.disable(2);
				else e.share *= .84, H && (H.scale *= .85);
			}
		},
		stop() {
			$?.close(), c.removeEventListener("start", ir);
			for (let e of [
				L.sky,
				L.walls.g,
				L.road.m,
				...z
			]) o.remove(e), e.traverse?.((e) => {
				e.material?.dispose?.();
			}), e.geometry?.dispose();
			S.scene.traverse((e) => e.geometry?.dispose()), B && (o.remove(B.group), B.close());
			for (let e of [
				C,
				E,
				k,
				A,
				j,
				...te.map((e) => e[2])
			]) e?.dispose();
			if (H?.close(), lt?.dispose(), U?.rt.dispose(), st.dispose(), m.uPass.value = 0, m.uBackOn.value = 0, m.uBack.value = null, ar.close(), Z?.removeFromParent(), m.uStrip.value = null, X.level) {
				for (let t of e.outer) t.layers.enable(2);
				e.share = 1;
			}
			for (let e of ["FR", "FL"]) d[e][0].rotation.y = 0;
			for (let t of [
				"Steer",
				"Wiper1",
				"Wiper2"
			]) f[t] && (f[t].now = 0, e.turn(t));
			u.rotation.set(0, 0, 0);
			let t = e.kit();
			t && (t.U.uSweep.value.w = 0), o.environment = V.env, o.environmentIntensity = 1, o.background = V.bg, a.toneMappingExposure = V.exp, o.environmentRotation.y = V.turn, e.want.speed = 0, e.now.speed = 0, s.far = V.far, e.floor.visible = !0, l.jump("outside"), e.homeAgain();
		}
	};
	return await a.compileAsync(o, s).catch(() => {}), ti;
}
export { nn as start };
