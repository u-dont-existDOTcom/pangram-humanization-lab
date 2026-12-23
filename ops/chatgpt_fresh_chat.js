// Sends one prompt to a fresh ChatGPT temporary chat, from the page of that chat (https://chatgpt.com/?temporary-chat=true).
// Worked on 2026-12-23 in the Claude app's built-in browser, with the interface in French. Set T to the prompt, then run.
// It switches personalization off (a new chat can come up with it on), pastes in pieces (a long paste turns into an
// attachment), and sends only if the box holds exactly the prompt, personalization is off and the effort is "Très élevé".
const T = '';   // or JSON.parse(localStorage.getItem('wavetmp')).NAME, removed from localStorage when the wave ends
const w = ms => new Promise(r => setTimeout(r, ms)), all = () => [...document.querySelectorAll('button')];
const B = l => all().find(b => b.getAttribute('aria-label') === l);
const press = x => { for (const ty of ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click']) x.dispatchEvent(new (ty.startsWith('pointer') ? PointerEvent : MouseEvent)(ty, {bubbles: true, cancelable: true, button: 0, pointerId: 1, pointerType: 'mouse'})); };
for (let i = 0; i < 30 && !document.querySelector('.ProseMirror[contenteditable="true"]'); i++) await w(500);
await w(2500);
const p = all().find(b => b.innerText.trim() === 'Personnalisé');
if (p) { press(p); await w(800); press([...document.querySelectorAll('[role^="menuitem"],[role="option"]')].find(x => x.innerText.startsWith('Non personnalisé'))); await w(1000); }
const e = document.querySelector('.ProseMirror[contenteditable="true"]'); e.focus();
const lines = T.split('\n'); let chunks = [], c = '';
for (const l of lines) { if ((c + l).length > 3500) { chunks.push(c); c = ''; } c += l + '\n'; }
chunks.push(c.replace(/\n$/, ''));
for (const ch of chunks) { const dt = new DataTransfer(); dt.setData('text/plain', ch); e.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); await w(900); }
const m = document.querySelector('main').innerText, same = e.innerText.replace(/\s/g, '') === T.replace(/\s/g, '');
const ok = same && m.includes('Non personnalisé') && m.includes('Très élevé');
if (ok) { B('Envoyer').click(); await w(2000); }
({same, ok, running: !!B('Arrêter')});
// To read the answer later, from the same tab (never leave or reload it: a temporary chat can't be reopened):
// ({running: !!B('Arrêter'), text: document.querySelector('main').innerText.split('ChatGPT a dit :').pop()})
