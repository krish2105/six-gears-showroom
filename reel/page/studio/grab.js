// site3d/grab.js
var e = /* @__PURE__ */ new Map(), t = (e) => new Promise((t) => setTimeout(t, e));
async function n(e, t, n, r) {
	let i = new AbortController(), a, o = () => {
		clearTimeout(a), a = setTimeout(() => i.abort(/* @__PURE__ */ Error("nothing arrived for 20 seconds")), 2e4);
	};
	o();
	try {
		let a = await fetch(e, {
			signal: i.signal,
			cache: n ? "reload" : "default",
			...r ? { priority: r } : {}
		});
		if (!a.ok) throw Object.assign(/* @__PURE__ */ Error("answer " + a.status), { final: a.status < 500 && a.status !== 429 });
		let s = a.headers.get("content-encoding") ? 0 : +a.headers.get("content-length"), c = [], l = a.body.getReader(), u = 0;
		for (;;) {
			let { done: e, value: n } = await l.read();
			if (e) break;
			o(), c.push(n), u += n.length, t(s ? Math.min(1, u / s) : .5);
		}
		if (s && u < s) throw Error("only a part arrived");
		return new Blob(c, { type: a.headers.get("content-type") ?? "" });
	} finally {
		clearTimeout(a);
	}
}
function r(r, { onProgress: i, priority: a, keep: o } = {}) {
	r = new URL(r, document.baseURI).href;
	let s = e.get(r);
	if (!s) {
		e.set(r, s = {
			ears: /* @__PURE__ */ new Set(),
			at: 0
		});
		let i = (e) => {
			s.at = e;
			for (let t of s.ears) t(e);
		}, o = () => {
			e.get(r) === s && e.delete(r);
		};
		s.file = (async () => {
			let e;
			for (let o of [
				0,
				700,
				2500
			]) {
				o && await t(o);
				try {
					return await n(r, i, o > 0, a);
				} catch (t) {
					if (e = t, t.final) break;
				}
			}
			throw o(), Object.assign(/* @__PURE__ */ Error(`${new URL(r).pathname} did not arrive: ${e?.message}`), { name: "Missing" });
		})(), s.off = o;
	}
	return i && (s.ears.add(i), s.at && i(s.at)), o || s.file.then(s.off, () => {}), s.file;
}
var i = async (e) => JSON.parse(await (await r(e)).text());
async function a(e, t, n) {
	let i = URL.createObjectURL(await r(t, { onProgress: n }));
	try {
		return await e.loadAsync(i);
	} finally {
		URL.revokeObjectURL(i);
	}
}
export { i as facts, r as grab, a as through };
