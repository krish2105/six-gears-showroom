// site3d/grab.js
var e = "?v=6", t = {
	"models/bay-lite.glb": 589916,
	"models/bay.glb": 1678676,
	"models/cabin-lite.glb": 1313892,
	"models/cabin.glb": 6025688,
	"models/car-lite.glb": 3361948,
	"models/car.glb": 9295380,
	"models/face-lite.glb": 706412,
	"models/face.glb": 1547908,
	"models/shadow.webp": 63588,
	"hdri/dusk-e.hdr": 131121,
	"hdri/dusk.webp": 1143964,
	"hdri/garage-e.hdr": 131121,
	"hdri/garage.webp": 924856,
	"hdri/roof-e.hdr": 131121,
	"hdri/roof.webp": 672014,
	"hdri/street-e.hdr": 131121,
	"hdri/street.webp": 0xf4846,
	"hdri/track-e.hdr": 131121,
	"hdri/track.webp": 846106,
	"world/amer-ring.webp": 48064,
	"world/amer.glb": 1156060,
	"world/city-road.webp": 50102,
	"world/city-sheet.webp": 257966,
	"world/city.glb": 1497952,
	"world/coast-bush.webp": 159408,
	"world/coast-coconut.webp": 181978,
	"world/coast-sheet.webp": 144090,
	"world/coast-small.webp": 267478,
	"world/coast.glb": 249284,
	"world/coast.hdr": 1061624,
	"world/dubai-bush.webp": 162418,
	"world/dubai-date.webp": 422582,
	"world/dubai-sheet.webp": 190038,
	"world/dubai.glb": 423180,
	"world/dubai.hdr": 1115880,
	"world/hills-bush.webp": 239836,
	"world/hills-fern.webp": 75388,
	"world/hills-jacaranda.webp": 551398,
	"world/hills-sheet.webp": 210874,
	"world/hills-small.webp": 379826,
	"world/hills.glb": 285720,
	"world/hills.hdr": 1174053,
	"world/horn.wav": 126496,
	"world/india-sheet.webp": 682918,
	"world/jaipur-sheet.webp": 1060892,
	"world/jln-road.webp": 57598,
	"world/jln.glb": 2056416,
	"world/kartavya.glb": 508508,
	"world/ladakh-ring.webp": 184436,
	"world/ladakh.glb": 411772,
	"world/marine-ring.webp": 44122,
	"world/marine-road.webp": 78762,
	"world/marine.glb": 1322768,
	"world/nahargarh-ring.webp": 292202,
	"world/nahargarh.glb": 705216,
	"world/pinkcity.glb": 2347508,
	"world/plant-day-ashoka.webp": 132612,
	"world/plant-day-bougain.webp": 171842,
	"world/plant-day-broad.webp": 258184,
	"world/plant-day-jacaranda.webp": 253154,
	"world/plant-day-poplar.webp": 122926,
	"world/plant-day-small.webp": 271760,
	"world/plant-day-thor.webp": 141368,
	"world/plant-dusk-ashoka.webp": 135270,
	"world/plant-dusk-bougain.webp": 168112,
	"world/plant-dusk-broad.webp": 246062,
	"world/plant-dusk-thor.webp": 144654,
	"world/plant-night-ashoka.webp": 136326,
	"world/plant-night-bougain.webp": 177632,
	"world/plant-night-broad.webp": 264938,
	"world/plant-night-bush.webp": 235614,
	"world/rann.glb": 476076,
	"world/statue-road.webp": 43758,
	"world/statue.glb": 1377084,
	"world/tar-n.webp": 58098,
	"world/tar.webp": 364966,
	"world/traffic-lite.glb": 2186388,
	"world/traffic.glb": 2969184
}, n = (e) => t[new URL(e, document.baseURI).pathname.split("/").slice(-2).join("/")] ?? 0, r = 0;
globalThis.carBusy = () => r > 0;
var i = (e) => e.includes("/world/"), a = /* @__PURE__ */ new Map(), o = (e) => new Promise((t) => setTimeout(t, e));
async function s(e, t, r, i, a) {
	let o = new AbortController();
	a.cut = () => o.abort(/* @__PURE__ */ Error("not needed any more"));
	let s, c = () => {
		clearTimeout(s), s = setTimeout(() => o.abort(/* @__PURE__ */ Error("nothing arrived for 20 seconds")), 2e4);
	};
	c();
	try {
		let a = await fetch(e, {
			signal: o.signal,
			cache: r ? "reload" : "default",
			...i ? { priority: i } : {}
		});
		if (!a.ok) throw Object.assign(/* @__PURE__ */ Error("answer " + a.status), { final: a.status < 500 && a.status !== 429 });
		let s = a.headers.get("content-encoding") ? 0 : +a.headers.get("content-length"), l = s || n(e), u = [], d = a.body.getReader(), f = 0;
		for (;;) {
			let { done: e, value: n } = await d.read();
			if (e) break;
			c(), u.push(n), f += n.length, t(l ? Math.min(.99, f / l) : .5);
		}
		if (s && f < s) throw Error("only a part arrived");
		return new Blob(u, { type: a.headers.get("content-type") ?? "" });
	} finally {
		clearTimeout(s);
	}
}
function c(e, { onProgress: t, priority: n, keep: c, signal: l } = {}) {
	e = new URL(e, document.baseURI).href;
	let u = a.get(e);
	if (!u) {
		a.set(e, u = {
			ears: /* @__PURE__ */ new Set(),
			at: 0,
			users: 0
		});
		let t = (e) => {
			u.at = e;
			for (let t of u.ears) t(e);
		}, l = () => {
			a.get(e) === u && a.delete(e);
		};
		u.file = (async () => {
			let a;
			c || r++;
			try {
				for (let r of [
					0,
					700,
					2500
				]) {
					if (r && await o(r), u.dead) break;
					try {
						let a = await s(e, t, r > 0, n, u);
						return u.done = i(e), a;
					} catch (e) {
						if (a = e, e.final) break;
					}
				}
			} finally {
				c || r--;
			}
			throw l(), Object.assign(/* @__PURE__ */ Error(`${new URL(e).pathname} did not arrive: ${a?.message}`), { name: "Missing" });
		})(), u.off = l;
	}
	return t && (u.ears.add(t), u.at && t(u.at)), !c && !i(e) && u.file.then(u.off, () => {}), u.users++, l ? new Promise((e, t) => {
		u.file.then(e, t);
		let n = () => {
			t(l.reason), !--u.users && !u.done && (u.dead = !0, u.off(), u.cut?.());
		};
		l.aborted ? n() : l.addEventListener("abort", n, { once: !0 });
	}) : u.file;
}
var l = async (e, t) => JSON.parse(await (await c(e, t)).text());
async function u(e, t, n, r, i) {
	let a = URL.createObjectURL(await c(t, {
		onProgress: n,
		signal: r,
		priority: i
	}));
	try {
		return await e.loadAsync(a);
	} finally {
		URL.revokeObjectURL(a);
	}
}
function d({ base: t = "", onProgress: r, priority: i, whole: a } = {}) {
	let o = [
		`models/car${a ? "" : "-lite"}.glb${e}`,
		"models/car.json?v=6",
		"models/shadow.webp",
		"hdri/track-e.hdr?v=1",
		"hdri/track.webp?v=2",
		"world/tar.webp?v=2"
	].map((e) => t + e), s = o.map((e) => n(e) || 9e3), l = o.map(() => 0), u = s.reduce((e, t) => e + t), d = 0;
	return Promise.all(o.map((e, t) => c(e, {
		keep: !0,
		priority: i,
		onProgress: (e) => {
			l[t] = e * s[t];
			let n = l.reduce((e, t) => e + t) / u;
			n > d && r?.(d = n);
		}
	})));
}
export { e as MODEL, d as early, l as facts, c as grab, n as sizeOf, u as through };
