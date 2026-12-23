import { c as e, n as t } from "./glsl.js";
import { Cn as n, _t as r, b as i, et as a, f as o, gt as s, kn as c, nr as l, rt as u, tr as d, tt as f, u as p, zt as m } from "./three.core.js";
// site3d/screens.js
var h = "Hanken, system-ui, sans-serif", g = "Anybody, Hanken, sans-serif", _ = "#eef3f8", v = "#8f9ba8", y = "#4fb3ff", b = "#ff9a3d", x = (e, t, n, r, i, a = _, o = "left", s = h, c = 600) => {
	e.font = `${c} ${i}px ${s}`, e.fillStyle = a, e.textAlign = o, e.textBaseline = "alphabetic", e.fillText(t, n, r);
}, S = (e, t, n, r, i, a, o) => {
	e.beginPath(), e.roundRect(t, n, r, i, a), e.fillStyle = o, e.fill();
}, C = (e, t, n, r) => {
	e.beginPath(), t.forEach(([t, n], r) => r ? e.lineTo(t, n) : e.moveTo(t, n)), e.strokeStyle = n, e.lineWidth = r, e.lineJoin = e.lineCap = "round", e.stroke();
};
function w(e, t, n, r) {
	e.fillStyle = "#0a0f15", e.fillRect(0, 0, t, n), e.save(), e.beginPath(), e.roundRect(26, 74, 590, 424, 22), e.clip(), e.fillStyle = "#121c27", e.fillRect(26, 74, 590, 424);
	let i = r.trip * 34 % 340;
	e.translate(0, i);
	for (let t = -2; t < 4; t++) {
		let n = t * 170;
		e.fillStyle = t % 2 ? "#15242c" : "#16202c", e.fillRect(60, n, 210, 128), e.fillRect(372, n + 40, 220, 112), C(e, [[0, n - 18], [640, n + 14]], "#2a3a4b", 10), C(e, [[330, n], [332, n + 170]], "#33475b", 20);
	}
	for (let t of [
		48,
		286,
		604
	]) C(e, [[t, -600], [t + 6, 900]], "#22303f", 7);
	e.translate(0, -i), C(e, [[331, 500], [331, 74]], y, 11), e.beginPath(), e.moveTo(331, 352), e.lineTo(353, 402), e.lineTo(331, 390), e.lineTo(309, 402), e.closePath(), e.fillStyle = "#fff", e.fill(), e.restore(), S(e, 44, 92, 262, 74, 14, "rgba(8,12,17,.86)"), C(e, [
		[70, 148],
		[70, 120],
		[92, 120]
	], _, 6), C(e, [
		[84, 110],
		[95, 120],
		[84, 130]
	], _, 6), x(e, `${Math.max(100, 900 - Math.round(r.trip * 100) * 10 % 800)} m`, 112, 126, 27), x(e, r.road, 112, 153, 20, v), x(e, r.time, 34, 52, 34, _, "left", g, 650), x(e, `${r.out}°C`, t - 34, 52, 28, _, "right"), x(e, r.where, t / 2, 50, 22, v, "center"), S(e, 640, 74, 358, 250, 22, "#131b25");
	let a = e.createLinearGradient(664, 98, 764, 198);
	a.addColorStop(0, b), a.addColorStop(1, "#8a2f5d"), S(e, 664, 98, 104, 104, 12, a), e.beginPath(), e.arc(716, 150, 26, 0, 7), e.fillStyle = "rgba(255,255,255,.88)", e.fill(), e.beginPath(), e.arc(716, 150, 7, 0, 7), e.fillStyle = "#8a2f5d", e.fill(), x(e, "Evening drive", 790, 142, 26), x(e, "Radio", 790, 172, 20, v), S(e, 664, 228, 310, 6, 3, "#2b3846"), S(e, 664, 228, 60 + r.trip * 9 % 240, 6, 3, b), e.fillStyle = _;
	for (let t of [812, 824]) e.fillRect(t, 256, 6, 34);
	for (let [t, n] of [[736, -1], [904, 1]]) e.beginPath(), e.moveTo(t - 12 * n, 258), e.lineTo(t + 12 * n, 273), e.lineTo(t - 12 * n, 288), e.fill(), e.fillRect(t + 12 * n - 2, 258, 4, 30);
	S(e, 640, 342, 358, 156, 22, "#131b25"), x(e, "Range", 664, 384, 20, v), x(e, `${r.range} km`, 664, 424, 34, _, "left", g, 650), x(e, "Average", 832, 384, 20, v), x(e, "16.4 km/l", 832, 422, 27), S(e, 664, 456, 310, 10, 5, "#2b3846"), S(e, 664, 456, 310 * r.fuel, 10, 5, y), [
		["Map", (t) => C(e, [
			[t - 13, 549],
			[t, 541],
			[t + 13, 549],
			[t, 570],
			[t - 13, 549]
		], _, 3.5)],
		["Radio", (t) => {
			C(e, [
				[t - 6, 566],
				[t - 6, 543],
				[t + 11, 540],
				[t + 11, 562]
			], _, 3.5);
		}],
		["Phone", (t) => {
			e.beginPath(), e.roundRect(t - 8, 540, 16, 29, 4), e.strokeStyle = _, e.lineWidth = 3.5, e.stroke();
		}],
		["Car", (t) => C(e, [
			[t - 17, 564],
			[t - 17, 554],
			[t - 9, 543],
			[t + 9, 543],
			[t + 17, 554],
			[t + 17, 564],
			[t - 17, 564]
		], _, 3.5)],
		["Camera", (t) => {
			e.beginPath(), e.roundRect(t - 16, 543, 32, 24, 5), e.strokeStyle = _, e.lineWidth = 3.5, e.stroke(), e.beginPath(), e.arc(t, 555, 6, 0, 7), e.stroke();
		}]
	].forEach(([n, r], i) => {
		let a = t * (i + .5) / 5;
		i || S(e, a - 74, 520, 148, 84, 16, "#1c2a39"), r(a), x(e, n, a, 594, 18, i ? v : _, "center");
	});
}
function T(e, t, n, r, i, a, o, s, c, l, u = 9e9) {
	let d = Math.PI * .78, f = Math.PI * 2.22, p = (e) => d + (f - d) * e / a;
	e.lineCap = "butt", e.beginPath(), e.arc(t, n, r, d, f), e.strokeStyle = "#1b2530", e.lineWidth = 18, e.stroke();
	let m = e.createLinearGradient(t - r, n, t + r, n);
	m.addColorStop(0, "#1d5f96"), m.addColorStop(1, y), e.beginPath(), e.arc(t, n, r, d, p(Math.min(i, a))), e.strokeStyle = i > u ? "#ff4b3a" : m, e.stroke();
	for (let i = 0; i <= a; i += o / 2) {
		let a = p(i), s = i % o ? 9 : 17;
		C(e, [[t + Math.cos(a) * (r - 13), n + Math.sin(a) * (r - 13)], [t + Math.cos(a) * (r - 13 - s), n + Math.sin(a) * (r - 13 - s)]], i >= u ? "#ff4b3a" : "#8495a6", i % o ? 2 : 3), i % o || x(e, String(i), t + Math.cos(a) * (r - 48), n + Math.sin(a) * (r - 48) + 8, 22, i >= u ? "#ff6a58" : "#aab6c2", "center");
	}
	let h = p(Math.min(i, a));
	C(e, [[t + Math.cos(h) * (r - 74), n + Math.sin(h) * (r - 74)], [t + Math.cos(h) * (r + 9), n + Math.sin(h) * (r + 9)]], "#fff", 5), x(e, l, t, n + 24, 74, _, "center", g, 700), x(e, c, t, n + 58, 22, v, "center"), s && x(e, s, t, n - 50, 20, v, "center");
}
function E(e, t, n, r) {
	if (r.modern) return D(e, t, n, r);
	if (e.fillStyle = "#05080b", e.fillRect(0, 0, t, n), T(e, 258, 262, 194, r.rpm / 1e3, 8, 1, "", "x 1000 rpm", (r.rpm / 1e3).toFixed(1), 6.5), T(e, t - 258, 262, 194, r.speed, 240, 40, "", "km/h", String(Math.round(r.speed))), S(e, 494, 92, 292, 300, 20, "#0e151d"), x(e, r.gear, t / 2, 226, 112, _, "center", g, 700), x(e, r.speed > 1 ? "Automatic" : "Ready", t / 2, 264, 24, v, "center"), C(e, [[524, 292], [756, 292]], "#22303d", 2), x(e, "Trip", 526, 334, 22, v), x(e, `${r.trip.toFixed(1)} km`, 754, 334, 24, _, "right"), x(e, "Range", 526, 370, 22, v), x(e, `${r.range} km`, 754, 370, 24, _, "right"), x(e, r.time, t / 2, 62, 28, _, "center"), r.lamps) {
		e.strokeStyle = "#4be08a", e.lineWidth = 4, e.beginPath(), e.arc(600, 440, 13, -Math.PI / 2, Math.PI / 2), e.closePath(), e.stroke();
		for (let t of [
			430,
			440,
			450
		]) C(e, [[592, t], [574, t + 5]], "#4be08a", 3.5);
	}
	r.belt && x(e, "Belts on", 690, 449, 22, v, "center"), S(e, 536, 472, 208, 7, 3, "#1b2530"), S(e, 536, 472, 208 * r.fuel, 7, 3, _);
}
function D(e, t, n, r) {
	let i = e.createLinearGradient(0, 0, 0, n);
	i.addColorStop(0, "#0a1420"), i.addColorStop(1, "#04070b"), e.fillStyle = i, e.fillRect(0, 0, t, n);
	let a = (t, n, r, i, a) => {
		e.lineWidth = 16, e.lineCap = "round", e.strokeStyle = "#1b2836", e.beginPath(), e.arc(t, 262, 186, r, i), e.stroke(), e.strokeStyle = a, e.beginPath(), e.arc(t, 262, 186, r, r + (i - r) * Math.max(.002, Math.min(1, n))), e.stroke();
	};
	a(228, r.rpm / 8e3, Math.PI * .75, Math.PI * 2.25, _), a(t - 228, r.speed / 240, Math.PI * .75, Math.PI * 2.25, y), x(e, (r.rpm / 1e3).toFixed(1), 228, 280, 92, _, "center", g, 650), x(e, "x 1000 rpm", 228, 326, 24, v, "center"), x(e, String(Math.round(r.speed)), t - 228, 280, 112, _, "center", g, 700), x(e, "km/h", t - 228, 326, 26, v, "center"), e.fillStyle = "#121e2a", e.beginPath(), e.moveTo(596, 150), e.lineTo(684, 150), e.lineTo(824, 392), e.lineTo(456, 392), e.closePath(), e.fill();
	for (let [t, n] of [[606, 490], [674, 790]]) C(e, [[t, 156], [n, 388]], r.speed > 1 ? y : "#3a4d60", 5);
	S(e, 598, 286, 84, 62, 16, "#c9d4de"), S(e, 608, 294, 64, 22, 8, "#26333f"), S(e, 602, 324, 16, 8, 3, "#e8483f"), S(e, 662, 324, 16, 8, 3, "#e8483f"), x(e, r.time, t / 2, 58, 28, _, "center"), x(e, r.gear, t / 2, 122, 58, _, "center", g, 700), x(e, `Trip ${r.trip.toFixed(1)} km`, 500, 440, 23, v), x(e, `${r.range} km left`, 780, 440, 23, v, "right"), S(e, 500, 462, 280, 7, 3, "#1b2530"), S(e, 500, 462, 280 * r.fuel, 7, 3, _);
}
function O(e, t, n, r) {
	e.fillStyle = "#04070a", e.fillRect(0, 0, t, n), x(e, "22°", 74, 104, 56, _, "center", g, 650), x(e, "Auto", 74, 142, 22, y, "center");
	for (let t = 0; t < 7; t++) S(e, 228 + t * 28, 108 - t * 9, 16, 22 + t * 9, 4, t < r.fan ? y : "#233140");
	x(e, "Fan", 326, 166, 20, v, "center"), x(e, "A/C", 508, 96, 34, y, "center"), S(e, 480, 108, 56, 5, 2, y), e.strokeStyle = _, e.lineWidth = 4;
	for (let t of [
		578,
		594,
		610
	]) e.beginPath(), e.moveTo(t, 106), e.bezierCurveTo(t - 9, 94, t + 9, 84, t, 70), e.stroke();
	x(e, "Rear", 594, 142, 20, v, "center"), x(e, "Off", 508, 162, 20, v, "center");
}
// site3d/detail.js
var k = 256;
function A(e) {
	let t = new Float32Array(k * k), n = (() => {
		let t = e === "pebble" ? 7 : 19;
		return () => (t = t * 16807 % 0x7fffffff) / 0x7fffffff;
	})();
	if (e === "pebble") {
		let e = Array.from({ length: 484 }, () => [n(), n()]);
		for (let n = 0; n < k; n++) for (let r = 0; r < k; r++) {
			let i = r / k * 22, a = n / k * 22, o = Math.floor(i), s = Math.floor(a), c = 9, l = 9;
			for (let t = -1; t < 2; t++) for (let n = -1; n < 2; n++) {
				let r = e[(s + t + 22) % 22 * 22 + (o + n + 22) % 22], u = Math.hypot(o + n + r[0] - i, s + t + r[1] - a);
				u < c ? (l = c, c = u) : u < l && (l = u);
			}
			t[n * k + r] = Math.min(1, (l - c) * 2.6) ** .6;
		}
	} else for (let e = 0, r = 2; e < 4; e++, r *= 2) {
		let i = k / r, a = Float32Array.from({ length: i * i }, n);
		for (let n = 0; n < k; n++) for (let o = 0; o < k; o++) {
			let s = Math.floor(o / r), c = Math.floor(n / r), l = o / r - s, u = n / r - c, d = (e, t) => a[(c + t) % i * i + (s + e) % i];
			t[n * k + o] += ((d(0, 0) * (1 - l) + d(1, 0) * l) * (1 - u) + (d(0, 1) * (1 - l) + d(1, 1) * l) * u) * [
				.34,
				.3,
				.22,
				.14
			][e];
		}
	}
	let r = new Uint8Array(k * k * 4), a = (e, n) => t[(n + k) % k * k + (e + k) % k], o = (e) => Math.max(0, Math.min(255, Math.round(e)));
	for (let e = 0; e < k; e++) for (let t = 0; t < k; t++) r.set([
		o(127.5 + (a(t + 1, e) - a(t - 1, e)) * 190),
		o(127.5 + (a(t, e + 1) - a(t, e - 1)) * 190),
		o(a(t, e) * 255),
		255
	], (e * k + t) * 4);
	return M(new i(r, k, k, m));
}
function j(e) {
	let t = document.createElement("canvas");
	t.width = t.height = 64;
	let n = t.getContext("2d");
	n.fillStyle = "#fff", n.fillRect(0, 0, 64, 64), n.fillStyle = "#000";
	for (let [t, r] of [[16, 16], [48, 48]]) n.beginPath(), n.arc(t, r, e, 0, 7), n.fill();
	return M(new p(t));
}
var M = (e) => (e.wrapS = e.wrapT = n, e.minFilter = f, e.magFilter = a, e.generateMipmaps = !0, e.anisotropy = 8, e.needsUpdate = !0, e), N = {
	Seat_Outer: [
		"pebble",
		.04,
		.34,
		.25
	],
	Seat_Centre: [
		"pebble",
		.04,
		.26,
		.1
	],
	Seat_Side: [
		"pebble",
		.04,
		.3,
		.14
	],
	Soft_Black: [
		"pebble",
		.026,
		.34,
		.25
	],
	Soft_Cream: [
		"pebble",
		.026,
		.26,
		.1
	],
	Dash_Grey: [
		"pebble",
		.018,
		.14,
		0
	],
	Wheel_Leather: [
		"pebble",
		.024,
		.3,
		.25
	],
	Plastic_Black: [
		"pebble",
		.016,
		.16,
		.1
	],
	Plastic_Grey: [
		"pebble",
		.016,
		.16,
		.1
	],
	Engine_Black: [
		"fuzz",
		.05,
		.2,
		.1
	],
	Alloy_Cast: [
		"fuzz",
		.045,
		.42,
		.25
	],
	Carpet: [
		"fuzz",
		.03,
		.9,
		.7
	],
	Felt: [
		"fuzz",
		.04,
		.6,
		.5
	],
	Headliner: [
		"fuzz",
		.03,
		.3,
		.12
	],
	Rubber_Mat: [
		"fuzz",
		.02,
		.25,
		.2
	],
	Decor: [
		"fuzz",
		.012,
		.05,
		0
	],
	Seal_Rubber: [
		"fuzz",
		.02,
		.12,
		.1
	],
	Belt: [
		"fuzz",
		.01,
		.3,
		.3
	]
}, P = /Screen|Piano|Chrome|Satin|Paint|Mirror/;
function F(n, i) {
	let a = {
		uGain: { value: 1 },
		uLift: { value: .8 },
		uOpen: { value: 0 },
		uUp: { value: new d(0, 1, 0) },
		uScreens: { value: 0 },
		uLamp: { value: 0 },
		uBoot: { value: 0 },
		uSweep: { value: new l(0, 0, 0, 0) },
		uSweepColor: { value: new o(1, .72, .4) },
		pebble: { value: null },
		fuzz: { value: null },
		perf: { value: null },
		mesh: { value: null }
	};
	a.pebble.value = A("pebble"), a.fuzz.value = A("fuzz"), a.perf.value = j(9), a.mesh.value = j(14);
	let f = (e, t, n) => {
		let r = document.createElement("canvas");
		r.width = e, r.height = t;
		let i = new p(r);
		return i.colorSpace = c, i.anisotropy = 8, {
			c: r,
			t: i,
			draw: (a) => {
				n(r.getContext("2d"), e, t, a), i.needsUpdate = !0;
			}
		};
	}, m = {
		Screen_Main: f(1024, 612, w),
		Screen_Cluster: f(1280, 500, E),
		Screen_Climate: f(640, 210, O)
	}, h = {};
	function g(n, r) {
		n.vertexColors = !0, n.polygonOffset = !0, n.polygonOffsetFactor = 1.5, n.polygonOffsetUnits = 6;
		let o = N[r], s = r === "Seat_Centre" ? [
			"perf",
			2 / .0085,
			.52
		] : r === "Speaker_Mesh" ? [
			"mesh",
			2 / .0052,
			.75
		] : null, c = r === "Cabin_Mirror";
		return n.defines = {
			...n.defines,
			...s ? { USE_UV: "" } : {}
		}, n.customProgramCacheKey = () => "lit-" + (o ? o.join() : "") + (s ? s.join() : "") + c, n.onBeforeCompile = (n) => {
			Object.assign(n.uniforms, a), c && (Object.assign(n.uniforms, {
				uBack: i.uBack,
				uBackM: i.uBackM,
				uBackOn: i.uBackOn
			}), n.fragmentShader = n.fragmentShader.replace("#include <common>", "#include <common>\n" + t).replace("#include <opaque_fragment>", e("vAt", !0))), n.vertexShader = n.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vAt, vDir;").replace("#include <project_vertex>", "#include <project_vertex>\nvAt = (modelMatrix * vec4(transformed, 1.)).xyz; vDir = objectNormal;"), n.fragmentShader = n.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vAt, vDir; uniform float uGain, uLift, uOpen, uScreens, uLamp, uBoot; uniform vec3 uUp, uSweepColor; uniform vec4 uSweep; uniform sampler2D pebble, fuzz, perf, mesh; vec3 skin; float crease = 1.;").replace("#include <color_fragment>", s ? `{ float d = texture2D(${s[0]}, vUv * ${s[1].toFixed(3)}).r; diffuseColor.rgb *= mix(${(1 - s[2]).toFixed(2)}, 1., d); }` : "").replace("#include <normal_fragment_maps>", o ? `{ vec3 o = normalize(vDir), a = abs(o); bool X = a.x > a.y && a.x > a.z, Y = !X && a.y > a.z; vec2 q = (X ? vAt.zy : Y ? vAt.xz : vAt.xy) * ${(1 / o[1]).toFixed(3)}; vec3 t = texture2D(${o[0]}, q).rgb; vec2 e = (t.rg - .5) * ${(o[2] * 2).toFixed(3)}; vec3 b = X ? vec3(0., e.y, e.x) : Y ? vec3(e.x, 0., e.y) : vec3(e, 0.); normal = normalize(normal - mat3(viewMatrix) * b); crease = mix(1., .35 + .65 * t.b, ${o[3].toFixed(2)}); }` : "").replace("#include <aomap_fragment>", c ? "" : "#include <aomap_fragment>\n{ vec3 L = vColor.rgb * 1.275; L *= L; L = pow(L, vec3(uLift)) * crease * uGain * (1. + uOpen);\n  vec3 grey = vec3(.2126, .7152, .0722), sky = getIBLIrradiance((viewMatrix * vec4(0., 1., 0., 0.)).xyz), amb = mix(irradiance, sky, .55); amb = mix(vec3(dot(amb, grey)), amb, .38); // half from where the part faces, half from the sky; colours mix on the way in\n  reflectedLight.indirectDiffuse = amb * L * BRDF_Lambert(material.diffuseContribution);\n  reflectedLight.indirectSpecular = mix(vec3(dot(reflectedLight.indirectSpecular, grey)), reflectedLight.indirectSpecular, .45);\n  float o = clamp(dot(L, vec3(.30)), 0., 1.); reflectedLight.indirectSpecular *= o;\n#ifdef USE_CLEARCOAT\n  clearcoatSpecularIndirect *= o;\n#endif\n  vec3 n = normalize((vec4(normal, 0.) * viewMatrix).xyz), glow = vec3(0.);\n  if (uScreens > 0.) { vec3 a = vec3(.585, .905, 0.) - vAt, b = vec3(.62, .92, .354) - vAt; glow += uScreens * vec3(.50, .68, 1.) * (.020 * max(0., dot(n, normalize(a)) + .15) * smoothstep(.1, -.3, vAt.x - .585) / (dot(a, a) + .03) + .012 * max(0., dot(n, normalize(b)) + .15) * smoothstep(.1, -.3, vAt.x - .62) / (dot(b, b) + .03)); }\n  if (uLamp > 0.) { vec3 a = vec3(.30, 1.37, 0.) - vAt; glow += uLamp * vec3(1., .80, .56) * .16 * max(0., dot(n, normalize(a)) + .12) / (dot(a, a) + .05); }\n  if (uBoot > 0.) { vec3 a = vec3(-1.66, .92, .50) - vAt, b = vec3(-1.66, .92, -.50) - vAt; glow += uBoot * vec3(1., .88, .70) * step(vAt.x, -1.30) * (.10 * max(0., dot(n, normalize(a)) + .15) / (dot(a, a) + .05) + .05 * max(0., dot(n, normalize(b)) + .15) / (dot(b, b) + .05)); }\n  if (uSweep.w > 0.) { float r = (vAt.x - uSweep.x) * uSweep.y; glow += uSweepColor * uSweep.w * exp(-r * r) * sqrt(L) * (.35 + .65 * max(0., dot(n, normalize(vec3(.35, .8, uSweep.z))))); } // a street lamp passing by\n  reflectedLight.indirectDiffuse += glow * material.diffuseContribution * crease; reflectedLight.indirectSpecular += glow * .03 * (1. - roughnessFactor); }");
		}, n;
	}
	let _ = (e, t) => h[e] ??= (() => {
		let i = n.materials[e] ?? {}, a = (e) => new o().setRGB(...e, u);
		if (e === "Paint") {
			let n = t.clone();
			return n.onBeforeCompile = () => {}, n.clearcoat = .35, n.clearcoatRoughness = .32, n.roughness = .55, g(n, e);
		}
		let c = i.color && Math.max(...i.color) < .05 && i.metallic < .1 && !/Piano|Screen|Vent/.test(e) ? 1.7 : 1, l = new (i.coat > .05 ? s : r)({
			color: i.color ? a(i.color.map((e) => e * c)) : "#222",
			metalness: i.metallic ?? 0,
			roughness: i.rough ?? .5,
			side: 2
		});
		return i.coat > .05 && (l.clearcoat = i.coat, l.clearcoatRoughness = .04), m[e] ? (l.color.set("#020203"), l.roughness = .22, l.clearcoat = .6, l.emissive = new o("#ffffff"), l.emissiveMap = m[e].t, l.emissiveIntensity = 1.05) : e === "Roof_Lens" ? (l.emissive = a([
			1,
			.82,
			.6
		]), l.emissiveIntensity = 0) : e === "Switch_Ink" ? (l.emissive = a([
			.9,
			.93,
			1
		]), l.emissiveIntensity = 0) : e === "Cabin_Mirror" && (l.envMapIntensity = .8), g(l, e);
	})(), v = {};
	return {
		U: a,
		look: _,
		mats: h,
		screens: m,
		dressed: (e) => {
			for (let [t, n] of [["Piping", [
				.3,
				.3,
				.31
			]], ["Stitch", [
				.3,
				.3,
				.31
			]]]) {
				let r = _(t);
				v[t] ??= r.color.clone(), e ? r.color.setRGB(...n, u) : r.color.copy(v[t]);
			}
		},
		glossy: (e) => P.test(e)
	};
}
export { F as dress };
