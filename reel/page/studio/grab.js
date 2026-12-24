// site3d/grab.js
var e = "?v=6", t = 0;
globalThis.carBusy = () => t > 0;
var n = (e) => e.includes("/world/"), r = /* @__PURE__ */ new Map(), i = (e) => new Promise((t) => setTimeout(t, e));
async function a(e, t, n, r, i) {
	let a = new AbortController();
	i.cut = () => a.abort(/* @__PURE__ */ Error("not needed any more"));
	let o, s = () => {
		clearTimeout(o), o = setTimeout(() => a.abort(/* @__PURE__ */ Error("nothing arrived for 20 seconds")), 2e4);
	};
	s();
	try {
		let i = await fetch(e, {
			signal: a.signal,
			cache: n ? "reload" : "default",
			...r ? { priority: r } : {}
		});
		if (!i.ok) throw Object.assign(/* @__PURE__ */ Error("answer " + i.status), { final: i.status < 500 && i.status !== 429 });
		let o = i.headers.get("content-encoding") ? 0 : +i.headers.get("content-length"), c = [], l = i.body.getReader(), u = 0;
		for (;;) {
			let { done: e, value: n } = await l.read();
			if (e) break;
			s(), c.push(n), u += n.length, t(o ? Math.min(1, u / o) : .5);
		}
		if (o && u < o) throw Error("only a part arrived");
		return new Blob(c, { type: i.headers.get("content-type") ?? "" });
	} finally {
		clearTimeout(o);
	}
}
function o(e, { onProgress: o, priority: s, keep: c, signal: l } = {}) {
	e = new URL(e, document.baseURI).href;
	let u = r.get(e);
	if (!u) {
		r.set(e, u = {
			ears: /* @__PURE__ */ new Set(),
			at: 0,
			users: 0
		});
		let o = (e) => {
			u.at = e;
			for (let t of u.ears) t(e);
		}, l = () => {
			r.get(e) === u && r.delete(e);
		};
		u.file = (async () => {
			let r;
			c || t++;
			try {
				for (let t of [
					0,
					700,
					2500
				]) {
					if (t && await i(t), u.dead) break;
					try {
						let r = await a(e, o, t > 0, s, u);
						return u.done = n(e), r;
					} catch (e) {
						if (r = e, e.final) break;
					}
				}
			} finally {
				c || t--;
			}
			throw l(), Object.assign(/* @__PURE__ */ Error(`${new URL(e).pathname} did not arrive: ${r?.message}`), { name: "Missing" });
		})(), u.off = l;
	}
	return o && (u.ears.add(o), u.at && o(u.at)), !c && !n(e) && u.file.then(u.off, () => {}), u.users++, l ? new Promise((e, t) => {
		u.file.then(e, t);
		let n = () => {
			t(l.reason), !--u.users && !u.done && (u.dead = !0, u.off(), u.cut?.());
		};
		l.aborted ? n() : l.addEventListener("abort", n, { once: !0 });
	}) : u.file;
}
var s = async (e, t) => JSON.parse(await (await o(e, t)).text());
async function c(e, t, n, r) {
	let i = URL.createObjectURL(await o(t, {
		onProgress: n,
		signal: r
	}));
	try {
		return await e.loadAsync(i);
	} finally {
		URL.revokeObjectURL(i);
	}
}
export { e as MODEL, s as facts, o as grab, c as through };
