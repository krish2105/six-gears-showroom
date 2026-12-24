// The film as video, unpacked picture by picture on the visitor's video chip (WebCodecs).
// "lo" is tiny and arrives first, so there is always a moving picture; "hd" takes over as soon as it can keep up.
export async function openFilm(base = 'film/') {
  if (!('VideoDecoder' in window)) return null
  const ix = await (await fetch(base + 'index.json')).json(), GOP = ix.gop, N = ix.n
  const conf = (t) => ({ codec: t.codec, codedWidth: t.w, codedHeight: t.h, description: Uint8Array.from(atob(t.desc), (c) => c.charCodeAt(0)), optimizeForLatency: true, colorSpace: { primaries: 'bt709', transfer: 'iec61966-2-1', matrix: 'bt709', fullRange: false } })
  for (const k of ['lo', 'hd']) if (!(await VideoDecoder.isConfigSupported(conf(ix[k])).catch(() => null))?.supported) return null

  class Track {
    constructor(name, ahead, back) {
      Object.assign(this, { name, t: ix[name], ahead, back, seg: new Map(), pics: new Map(), fly: new Set(), next: -1, at: 0, dir: 1, broke: 0, stall: 0, good: 0, hold: 0, since: 0 })
      this.off = []; let o = 0; this.t.size.forEach((s, i) => { if (i % this.t.seg === 0) o = 0; this.off.push(o); o += s })
    }
    has(i) { return this.seg.has(Math.floor(i / this.t.seg)) }
    start() {
      this.next = -1; this.fly.clear(); this.stall = 0; const d = this.dec = new VideoDecoder({ output: (f) => this.out(f), error: () => { if (this.dec === d) this.fail(1) } })
      d.configure(this.broke > 2 ? { ...conf(this.t), hardwareAcceleration: 'prefer-software' } : conf(this.t))
    }
    fail(much) { // the video chip gave up or went quiet: a new start after a short breath, the third time without the chip; after five the page shows separate pictures
      const d = this.dec; this.dec = null; this.next = -1; this.fly.clear(); this.good = 0; this.broke += much; this.hold = performance.now() + 150 * this.broke; try { if (d && d.state !== 'closed') d.close() } catch {}
    }
    async out(f) { // copied at once: a video chip only lends its pictures
      const i = Math.round(f.timestamp / 1000); this.fly.delete(i); this.since = performance.now(); this.stall = 0; if (this.broke && ++this.good > 12) this.broke = this.good = 0; if (!this.near(i) || this.pics.has(i)) return f.close()
      const slot = { bm: null }; this.pics.set(i, slot); try { slot.bm = await createImageBitmap(f) } catch { try { const c = document.createElement('canvas'); c.width = this.t.w; c.height = this.t.h; c.getContext('2d', { alpha: false }).drawImage(f, 0, 0); slot.bm = c } catch {} }
      f.close(); if (!slot.bm) { if (this.pics.get(i) === slot) this.pics.delete(i) } else if (this.pics.get(i) !== slot) slot.bm.close?.(); else film.news = true
    }
    near(i) { const d = (i - this.at) * this.dir; return d >= -this.back - 1 && d <= this.ahead + GOP }
    drop(all) { for (const [i, p] of this.pics) if (all || !this.near(i)) { p.bm?.close?.(); this.pics.delete(i) } }
    want(at, dir, lo, hi) { // called for every screen update: keeps the pictures ahead of the visitor unpacked
      this.at = at; this.dir = dir; this.drop(); const now = performance.now(); if (this.broke > 4 && now > this.hold + 8000) this.broke = 3 /* and one more try later on */; if (this.broke > 4 || now < this.hold) return; if (!this.dec || this.dec.state === 'closed') try { this.start() } catch { return this.fail(1) }
      if (this.fly.size && now - this.since > 400) { this.since = now; if (this.stall++) return this.fail(2); this.dec.flush().catch(() => {}); this.next = -1; this.fly.clear() }
      let room = 10 - this.fly.size
      while (room > 0) {
        let j = -1; for (let k = 0; k <= this.ahead; k++) { const i = at + k * dir; if (i < lo || i > hi) break; if (!this.pics.has(i) && !this.fly.has(i)) { j = i; break } } if (j < 0 || !this.has(j)) return
        const key = j - j % GOP; let i = this.next >= key && this.next <= j ? this.next : key; if (!this.fly.size) this.since = performance.now()
        try { for (; i <= j; i++) { const o = this.off[i]; this.dec.decode(new EncodedVideoChunk({ type: i % GOP ? 'delta' : 'key', timestamp: i * 1000, duration: 33333, data: new Uint8Array(this.seg.get(Math.floor(i / this.t.seg)), o, this.t.size[i]) })); this.fly.add(i); room-- } } catch { return this.fail(1) } this.next = i
      }
    }
    get(i) { return this.pics.get(i)?.bm ?? null }
  }
  const phone = matchMedia('(pointer: coarse)').matches, lo = new Track('lo', 26, 10), hd = new Track('hd', phone ? 12 : 16, 9)

  // ---- fetching: whatever the visitor needs soonest, the tiny version first
  let jobs = 0, sharp = 0, fast = 0, at = 0, dir = 1; const asked = new Set()
  const pick = () => {
    const near = (t, from, to) => { for (let k = from; k <= to; k += 8) { const i = at + k * dir; if (i < 0 || i >= N) break; const s = Math.floor(i / t.t.seg); if (!asked.has(t.name + s)) return [t, s] } }
    const rest = (t) => { const L = Math.ceil(N / t.t.seg), h = Math.floor(at / t.t.seg); for (let k = 0; k < L; k++) for (const s of dir > 0 ? [h + k, h - k] : [h - k, h + k]) if (s >= 0 && s < L && !asked.has(t.name + s)) return [t, s] }
    // a moving picture beats a sharp one: while the tiny film is not all here, the sharp one gets one lane, and only when the visitor is slow enough to see it
    const l = near(lo, 0, 280) ?? (fast < 1.2 && sharp < 1 ? near(hd, 0, 24) : null) ?? rest(lo); if (l) return l; if (lo.seg.size < Math.ceil(N / lo.t.seg)) return null; return near(hd, 0, 64) ?? (window.carEarly?.(), near(hd, 0, 160)) ?? (window.carEarly?.() ? null : rest(hd))
  }
  const load = ([t, s], tries = 0) => { asked.add(t.name + s); jobs++; if (t === hd) sharp++; fetch(`${base}${ix.v}/${t.name}${String(s).padStart(2, '0')}.bin`).then((r) => { if (!r.ok) throw r.status; return r.arrayBuffer() }).then((b) => { t.seg.set(s, b); film.news = true }).catch(() => setTimeout(() => asked.delete(t.name + s), 1200)).finally(() => { jobs--; if (t === hd) sharp--; feed() }) }
  const feed = () => { if (window.carFirst?.()) return setTimeout(feed, 250); while (jobs < 4) { const p = pick(); if (!p) return; load(p) } }

  let soft = 0, lead = 0; const film = {
    news: true, tracks: { lo, hd }, get sick() { return lo.broke > 1 || hd.broke > 1 }, start(i = 0) { at = i; feed() }, ready: (i) => hd.has(i) && lo.has(i),
    // the picture for frame i (within lo..hi): the sharp one when the sharp ones keep up, else the tiny one, else the nearest there is
    want(i, d, a, b) { if (d) dir = Math.sign(d); fast += (Math.abs(d) - fast) * .15; at = i; if (jobs < 4 && !window.carFirst?.()) feed(); lo.want(i, dir, a, b); hd.want(i, dir, a, b) },
    get(i) {
      const h = hd.get(i), l = lo.get(i), now = performance.now(); if (!h) { soft = now; lead = 0 } else lead++
      if (h && (lead > 2 || !l || now - soft > 90)) return [h, i, 'hd']; if (l) return [l, i, 'lo']; if (h) return [h, i, 'hd']
      for (let k = 1; k < 24; k++) for (const j of [i - k * dir, i + k * dir]) { const p = hd.get(j) ?? lo.get(j); if (p) return [p, j, 'near'] } return null
    },
    exact: (i, kind) => (kind === 'hd' ? hd : lo).get(i), rest() { lo.drop(true); hd.drop(true) }
  }
  return film
}
