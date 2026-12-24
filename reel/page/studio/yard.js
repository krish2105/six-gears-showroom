import { Lt as e, M as t, On as n, Pn as r, at as i, m as a, mt as o, n as s, ot as c, sr as l, ur as u } from "./skin.js";
// site3d/yard.js
var d = Math.tan(32.5 * Math.PI / 180), f = 1.5, p = new l(0, 1, 0), m = new l(0, 0, 1), h = new e(-Math.SQRT1_2, 0, 0, Math.SQRT1_2);
function g(g, _, v) {
	let { gl: y, scene: b, cam: x, ctl: S, floor: C, eye: w } = g, T = y.domElement, E = new u(_), D = /* @__PURE__ */ new Map(), O = new e(), k = new e(), A = new t(), j = new l();
	E.colorSpace = r, w.jump("outside");
	let M = .62, N = 7.2, P = null, F = null, I = 0, L = 0, R = 0, z = !0, B = -1, V = null, H = 9, U = document.createElement("canvas");
	U.width = 512, U.height = 256;
	let W = U.getContext("2d", { willReadFrequently: !0 }), G = new a(U);
	Object.assign(G, {
		wrapS: n,
		colorSpace: "",
		generateMipmaps: !0,
		minFilter: c,
		magFilter: i
	});
	let K = () => {
		W.setTransform(1, 0, 0, 1, 0, 0), W.drawImage(_, 0, 0, 256, 256), W.setTransform(-1, 0, 0, 1, 512, 0), W.drawImage(_, 0, 0, 256, 256), G.needsUpdate = !0;
		let e = W.getImageData(0, 0, 256, 256).data, t = 0, n = 0;
		for (let r = 0; r < e.length; r += 388) t += .2126 * e[r] + .7152 * e[r + 1] + .0722 * e[r + 2], n++;
		let i = t / n / 255;
		if (Math.abs(i - B) > .06 && H > 2.5) {
			B = i, H = 0;
			let e = new a(U);
			e.mapping = 303, e.colorSpace = r;
			let t = g.pm.fromEquirectangular(e);
			e.dispose(), b.environment = t.texture, V?.dispose(), V = t;
		}
	};
	b.environmentRotation.set(0, 0, 0), b.environmentIntensity = 2.9, y.toneMappingExposure = 1.1, s.uSharp.value = G, s.uSharpOn.value = 1, s.uSharpAt.value.set(0, 1.6, f, 512), b.background = E, C.visible = !1, S.enabled = !1, x.near = .1;
	let q = T.style.touchAction;
	T.style.touchAction = "none";
	let J = (e) => (j.set(0, 0, -1).applyQuaternion(e), Math.atan2(-j.x, -j.z)), Y = (t) => {
		if (t.beta === null || t.beta === void 0) return;
		let n = (screen.orientation?.angle ?? window.orientation ?? 0) * Math.PI / 180, r = Math.PI / 180;
		A.set(t.beta * r, (t.alpha ?? 0) * r, -(t.gamma ?? 0) * r, "YXZ"), O.setFromEuler(A).multiply(h).multiply(k.setFromAxisAngle(m, -n)), (F ??= new e()).copy(O), P ??= J(F);
	};
	addEventListener("deviceorientation", Y);
	let ee = (e) => {
		D.set(e.pointerId, [e.clientX, e.clientY]), R = 0;
		try {
			T.setPointerCapture(e.pointerId);
		} catch {}
		I = 0;
	}, X = (e) => {
		D.size === 1 && D.has(e.pointerId) && R < 8 && $.here(), D.delete(e.pointerId), I = 0;
	}, te = (e) => {
		let t = D.get(e.pointerId);
		if (!t) return;
		let n = e.clientX - t[0], r = e.clientY - t[1];
		if (t[0] = e.clientX, t[1] = e.clientY, R += Math.hypot(n, r), D.size > 1) {
			let [e, t] = [...D.values()], n = Math.hypot(e[0] - t[0], e[1] - t[1]);
			I && (N = o.clamp(N * I / n, 3.8, 16)), I = n;
		} else M -= n * .009;
	}, Z = (e) => {
		e.preventDefault(), N = o.clamp(N * Math.exp(e.deltaY * .001), 3.8, 16);
	}, Q = {
		pointerdown: ee,
		pointermove: te,
		pointerup: X,
		pointercancel: X
	};
	for (let e in Q) T.addEventListener(e, Q[e]);
	T.addEventListener("wheel", Z, { passive: !1 });
	let ne = () => {
		let e = (_.videoWidth || 16) / (_.videoHeight || 9), t = x.aspect, n = e < 1 ? d : d / e, r = n * e, i = t > e ? r / t : n;
		E.matrixAutoUpdate = !0, t > e ? (E.repeat.set(1, e / t), E.offset.set(0, (1 - e / t) / 2)) : (E.repeat.set(t / e, 1), E.offset.set((1 - t / e) / 2, 0));
		let a = 2 * Math.atan(i) * 180 / Math.PI;
		z && (N = o.clamp(2.75 / Math.min(r, i * t) + .5, 6, 13)), Math.abs(a - x.fov) > .01 && (x.fov = a, x.updateProjectionMatrix());
	}, $ = {
		place: {
			...v,
			where: "Your driveway",
			name: "At home"
		},
		name: "yard",
		gear: 1,
		rpm: 850,
		get far() {
			return N;
		},
		get turn() {
			return M;
		},
		get feels() {
			return !!F;
		},
		here() {
			F && (P = J(F));
		},
		step(e) {
			ne(), x.position.set(Math.sin(M) * N, f, Math.cos(M) * N), F ? (k.setFromAxisAngle(p, M - P).multiply(F), z ? x.quaternion.copy(k) : x.quaternion.slerp(k, 1 - Math.exp(-e * 22))) : x.lookAt(0, .62, 0), z = !1, H += e, (L -= e) < 0 && _.readyState > 1 && (L = .5, K());
		},
		photo(e) {
			y.render(b, x);
			let t = document.createElement("canvas"), n = t.width = T.width, r = t.height = T.height, i = t.getContext("2d");
			i.drawImage(T, 0, 0);
			let a = Math.round(Math.min(n, r) / 38);
			return i.font = `600 ${a}px Hanken, sans-serif`, i.fillStyle = "rgba(255,255,255,.85)", i.shadowColor = "rgba(0,0,0,.6)", i.shadowBlur = a * .5, i.fillText(e, a * 1.4, r - a * 1.3), new Promise((e) => t.toBlob(e, "image/jpeg", .93));
		},
		stop() {
			removeEventListener("deviceorientation", Y);
			for (let e in Q) T.removeEventListener(e, Q[e]);
			T.removeEventListener("wheel", Z), T.style.touchAction = q, b.background = null, E.dispose(), G.dispose(), V?.dispose(), S.enabled = !0, w.jump("outside"), g.homeAgain();
		}
	};
	return $;
}
export { g as start };
