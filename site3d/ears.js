// One sound engine for the whole page. Safari lets it start only from a click and may keep the question open for good, so nobody ever waits for it: whatever is wanted starts with the next touch.
let ac, wanted = 0
export const ears = () => ac ??= new (globalThis.AudioContext ?? globalThis.webkitAudioContext)()
export const listen = () => { const c = ears(); if (c.state !== 'running') c.resume().catch(() => {}); return c }
export const want = (n) => { wanted += n; if (wanted) listen() }
for (const k of ['pointerdown', 'pointerup', 'keydown']) globalThis.addEventListener?.(k, () => { if (ac && wanted && ac.state !== 'running') ac.resume().catch(() => {}) }, { capture: true, passive: true })
