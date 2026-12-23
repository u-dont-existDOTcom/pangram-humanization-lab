#!/usr/bin/env python3
"""Records a wave's Pangram results against its predictions and writes results.json.

wave_record.py TOOLS WAVE_DIR RESULTS.json [--batch web-batch-1.json] [--out results.json]
RESULTS.json is what the page's reader returns: {id: [headline, AI likelihood, words, version, "ISO time Z", uuid,
["Human High 272 | first words", ...]]}. The verdict: Human when every window is Human, AI when every window is AI, else Mixed."""
import argparse, json, pathlib, subprocess, sys
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('tools'); p.add_argument('wave'); p.add_argument('results'); p.add_argument('--batch', default='web-batch-1.json'); p.add_argument('--out', default='results.json')
a = p.parse_args(); W = pathlib.Path(a.wave)
sha = {k: h for k, t, h in json.loads((W / a.batch).read_text('utf-8'))}; out = []; bad = 0
for k, (head, ai, words, version, at, uuid, wins) in json.loads(pathlib.Path(a.results).read_text('utf-8')).items():
    labels = {w.split()[0] for w in wins}; v = 'Human' if labels == {'Human'} else 'AI' if labels == {'AI'} else 'Mixed'
    link = 'https://www.pangram.com/history/' + uuid; shade = '; '.join(w.split(' | ')[0] for w in wins)
    out.append(dict(id=k, sha256=sha[k], link=link, version=version, route='web app', headline=head, ai_likelihood=ai, words=words, at=at, windows=wins))
    r = subprocess.run([sys.executable, str(pathlib.Path(a.tools) / 'pangram_ledger.py'), 'result', str(W / 'ledger.jsonl'), '--sha', sha[k], '--verdict', v, '--link', link, '--headline', head,
                        '--ai-fraction', str(round(ai, 2)), '--words', str(words), '--shading', shade, '--detector', 'Pangram %s (web app)' % version, '--at', at], capture_output=True, text=True)
    bad |= r.returncode; print((r.stdout + r.stderr).strip()[-300:])
(W / a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n', 'utf-8'); sys.exit(bad)
