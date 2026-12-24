import { An as e, Nt as t, O as n, nt as r, or as i, rr as a, tt as o, u as s, ut as c, wn as ee } from "./three.core.js";
import { n as l } from "./skin.js";
// site3d/yard.js
var u = Math.tan(32.5 * Math.PI / 180), d = 1.5, f = new a(0, 1, 0), p = new a(0, 0, 1), m = new t(-Math.SQRT1_2, 0, 0, Math.SQRT1_2);
function h(h, g, _) {
	let { gl: v, scene: y, cam: b, ctl: x, floor: S, eye: C } = h, w = v.domElement, T = new i(g), E = /* @__PURE__ */ new Map(), D = new t(), O = new t(), k = new n(), A = new a();
	T.colorSpace = e, C.jump("outside");
	let j = .62, M = 7.2, N = null, P = null, F = 0, I = 0, L = 0, R = !0, z = -1, B = null, V = 9, H = document.createElement("canvas");
	H.width = 512, H.height = 256;
	let U = H.getContext("2d", { willReadFrequently: !0 }), W = new s(H);
	Object.assign(W, {
		wrapS: ee,
		colorSpace: "",
		generateMipmaps: !0,
		minFilter: r,
		magFilter: o
	});
	let G = () => {
		U.setTransform(1, 0, 0, 1, 0, 0), U.drawImage(g, 0, 0, 256, 256), U.setTransform(-1, 0, 0, 1, 512, 0), U.drawImage(g, 0, 0, 256, 256), W.needsUpdate = !0;
		let t = U.getImageData(0, 0, 256, 256).data, n = 0, r = 0;
		for (let e = 0; e < t.length; e += 388) n += .2126 * t[e] + .7152 * t[e + 1] + .0722 * t[e + 2], r++;
		let i = n / r / 255;
		if (Math.abs(i - z) > .06 && V > 2.5) {
			z = i, V = 0;
			let t = new s(H);
			t.mapping = 303, t.colorSpace = e;
			let n = h.pm.fromEquirectangular(t);
			t.dispose(), y.environment = n.texture, B?.dispose(), B = n;
		}
	};
	y.environmentRotation.set(0, 0, 0), y.environmentIntensity = 2.9, v.toneMappingExposure = 1.1, l.uSharp.value = W, l.uSharpOn.value = 1, l.uSharpAt.value.set(0, 1.6, d, 512), y.background = T, S.visible = !1, x.enabled = !1, b.near = .1;
	let K = w.style.touchAction;
	w.style.touchAction = "none";
	let q = (e) => (A.set(0, 0, -1).applyQuaternion(e), Math.atan2(-A.x, -A.z)), J = (e) => {
		if (e.beta === null || e.beta === void 0) return;
		let n = (screen.orientation?.angle ?? window.orientation ?? 0) * Math.PI / 180, r = Math.PI / 180;
		k.set(e.beta * r, (e.alpha ?? 0) * r, -(e.gamma ?? 0) * r, "YXZ"), D.setFromEuler(k).multiply(m).multiply(O.setFromAxisAngle(p, -n)), (P ??= new t()).copy(D), N ??= q(P);
	};
	addEventListener("deviceorientation", J);
	let Y = (e) => {
		E.set(e.pointerId, [e.clientX, e.clientY]), L = 0;
		try {
			w.setPointerCapture(e.pointerId);
		} catch {}
		F = 0;
	}, X = (e) => {
		E.size === 1 && E.has(e.pointerId) && L < 8 && $.here(), E.delete(e.pointerId), F = 0;
	}, te = (e) => {
		let t = E.get(e.pointerId);
		if (!t) return;
		let n = e.clientX - t[0], r = e.clientY - t[1];
		if (t[0] = e.clientX, t[1] = e.clientY, L += Math.hypot(n, r), E.size > 1) {
			let [e, t] = [...E.values()], n = Math.hypot(e[0] - t[0], e[1] - t[1]);
			F && (M = c.clamp(M * F / n, 3.8, 16)), F = n;
		} else j -= n * .009;
	}, Z = (e) => {
		e.preventDefault(), M = c.clamp(M * Math.exp(e.deltaY * .001), 3.8, 16);
	}, Q = {
		pointerdown: Y,
		pointermove: te,
		pointerup: X,
		pointercancel: X
	};
	for (let e in Q) w.addEventListener(e, Q[e]);
	w.addEventListener("wheel", Z, { passive: !1 });
	let ne = () => {
		let e = (g.videoWidth || 16) / (g.videoHeight || 9), t = b.aspect, n = e < 1 ? u : u / e, r = n * e, i = t > e ? r / t : n;
		T.matrixAutoUpdate = !0, t > e ? (T.repeat.set(1, e / t), T.offset.set(0, (1 - e / t) / 2)) : (T.repeat.set(t / e, 1), T.offset.set((1 - t / e) / 2, 0));
		let a = 2 * Math.atan(i) * 180 / Math.PI;
		R && (M = c.clamp(2.75 / Math.min(r, i * t) + .5, 6, 13)), Math.abs(a - b.fov) > .01 && (b.fov = a, b.updateProjectionMatrix());
	}, $ = {
		place: {
			..._,
			where: "Your driveway",
			name: "At home"
		},
		name: "yard",
		gear: 1,
		rpm: 850,
		get far() {
			return M;
		},
		get turn() {
			return j;
		},
		get feels() {
			return !!P;
		},
		here() {
			P && (N = q(P));
		},
		step(e) {
			ne(), b.position.set(Math.sin(j) * M, d, Math.cos(j) * M), P ? (O.setFromAxisAngle(f, j - N).multiply(P), R ? b.quaternion.copy(O) : b.quaternion.slerp(O, 1 - Math.exp(-e * 22))) : b.lookAt(0, .62, 0), R = !1, V += e, (I -= e) < 0 && g.readyState > 1 && (I = .5, G());
		},
		photo(e) {
			v.render(y, b);
			let t = document.createElement("canvas"), n = t.width = w.width, r = t.height = w.height, i = t.getContext("2d");
			i.drawImage(w, 0, 0);
			let a = Math.round(Math.min(n, r) / 38);
			return i.font = `600 ${a}px Hanken, sans-serif`, i.fillStyle = "rgba(255,255,255,.85)", i.shadowColor = "rgba(0,0,0,.6)", i.shadowBlur = a * .5, i.fillText(e, a * 1.4, r - a * 1.3), new Promise((e) => t.toBlob(e, "image/jpeg", .93));
		},
		stop() {
			removeEventListener("deviceorientation", J);
			for (let e in Q) w.removeEventListener(e, Q[e]);
			w.removeEventListener("wheel", Z), w.style.touchAction = K, y.background = null, T.dispose(), W.dispose(), B?.dispose(), x.enabled = !0, C.jump("outside"), h.homeAgain();
		}
	};
	return $;
}
export { h as start };
