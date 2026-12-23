// Helpers for a wave's ChatGPT tabs in the Claude app's built-in browser (worked 23 Dec 2026, wave 23; interface in French).
// Put this file's text in localStorage once: localStorage.setItem('wavejs', TEXT). Then start every script with eval(localStorage.getItem('wavejs')).
// waveSend(prompt, name): on https://chatgpt.com/?temporary-chat=true, sends only if the box holds exactly the prompt, the chat is not personalized and the effort is "Très élevé".
// waveSave(): when the answer is finished, keeps it in localStorage as 'wave_' + name. Remove 'wavejs' and every 'wave_' key at the end.
globalThis.waveSend = async (T, name) => {
  const w = ms => new Promise(r => setTimeout(r, ms)), all = () => [...document.querySelectorAll('button')], B = l => all().find(b => b.getAttribute('aria-label') === l);
  const press = x => { for (const ty of ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click']) x.dispatchEvent(new (ty.startsWith('pointer') ? PointerEvent : MouseEvent)(ty, {bubbles: true, cancelable: true, button: 0, pointerId: 1, pointerType: 'mouse'})); };
  for (let i = 0; i < 30 && !document.querySelector('.ProseMirror[contenteditable="true"]'); i++) await w(500);
  await w(2500);
  const p = all().find(b => b.innerText.trim() === 'Personnalisé');
  if (p) { press(p); await w(800); press([...document.querySelectorAll('[role^="menuitem"],[role="option"]')].find(x => x.innerText.startsWith('Non personnalisé'))); await w(1000); }
  const e = document.querySelector('.ProseMirror[contenteditable="true"]'); e.focus();
  const chunks = []; let c = '';
  for (const l of T.split('\n')) { if ((c + l).length > 3500) { chunks.push(c); c = ''; } c += l + '\n'; }
  chunks.push(c.replace(/\n$/, ''));
  for (const ch of chunks) { const dt = new DataTransfer(); dt.setData('text/plain', ch); e.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); await w(900); }
  const m = document.querySelector('main').innerText, same = e.innerText.replace(/\s/g, '') === T.replace(/\s/g, '');
  const ok = same && m.includes('Non personnalisé') && m.includes('Très élevé');
  if (ok) { B('Envoyer').click(); sessionStorage.setItem('wavename', name); await w(2000); }
  return {name, same, ok, running: !!B('Arrêter')};
};
globalThis.waveRead = () => ({name: sessionStorage.getItem('wavename'), running: [...document.querySelectorAll('button')].some(b => b.getAttribute('aria-label') === 'Arrêter'), text: document.querySelector('main').innerText.split('ChatGPT a dit :').pop()});
globalThis.waveSave = () => { const r = waveRead(); if (r.running) return {name: r.name, running: true}; localStorage.setItem('wave_' + r.name, r.text); return {name: r.name, running: false, length: r.text.length, head: r.text.slice(0, 80)}; };
