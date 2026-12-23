#!/usr/bin/env python3
"""Records a wave text's sentence-by-sentence read and its prediction, before its Pangram check.

wave_predict.py TOOLS LEDGER.jsonl SPEC.json     (TOOLS: a joel-articles checkout's tools/humanization)
wave_predict.py TOOLS --sentences TEXT.txt       lists the sentences, so SPEC's notes match them one for one
SPEC.json: {"lineage", "text", "notes": [one specific, different note a sentence: why the reader is reading it and how it
follows], "cuts", "call": "Human|AI", "chance", "tells": [quotes from the text], "why", "decides", "arm", "short_ok",
"findings": [{"id", "before": the draft the reader saw, "quote": its sentence, "objection", "now": the sentence that fixes it,
"evidence": words of that sentence, "reason"}]}. Try it on a scratch ledger first; a refusal says what is missing."""
import json, pathlib, subprocess, sys, tempfile
tools = pathlib.Path(sys.argv[1]).resolve(); sys.path.insert(0, str(tools))
from sense_receipt import sentences
import early_read
if sys.argv[2] == '--sentences':
    for i, s in enumerate(sentences(pathlib.Path(sys.argv[3]).read_text('utf-8').rstrip('\n'))):
        print(i, s)
    sys.exit(0)
ledger, s = pathlib.Path(sys.argv[2]).resolve(), json.loads(pathlib.Path(sys.argv[3]).read_text('utf-8'))
parts = sentences(s['text'])
if len(parts) != len(s['notes']):
    sys.exit('%d sentences, %d notes' % (len(parts), len(s['notes'])))
form = early_read.template(s['text']); form.update(links=[[a, b] for a, b in zip(parts, s['notes'])], cuts=s['cuts'], status='PASS')
for f in s.get('findings', []):
    form['findings'].append({'id': f['id'], 'kind': 'other', 'prefix': f['before'][:f['before'].index(f['quote']) + len(f['quote'])], 'quote': f['quote'], 'objection': f['objection']})
    form['resolutions'].append({'id': f['id'], 'decision': 'fixed', 'sentence': f['now'], 'evidence': f['evidence'], 'reason': f['reason']})
bad = early_read.problems(s['text'], form)
if bad:
    sys.exit('\n'.join(bad))
d = pathlib.Path(tempfile.mkdtemp()); (d / 't.txt').write_text(s['text'], 'utf-8'); (d / 'r.json').write_text(json.dumps(form, ensure_ascii=False), 'utf-8')
cmd = [sys.executable, str(tools / 'pangram_ledger.py'), 'predict', str(ledger), '--lineage', s['lineage'], '--scope', 'section', '--text', str(d / 't.txt'), '--call', s['call'],
       '--chance', str(s['chance']), '--diagnosis', s['why'], '--decides', s['decides'], '--detector', 'Pangram 4.1 (web app)', '--early-read', str(d / 'r.json'), '--humanized', s['arm']]
if s.get('short_ok'):
    cmd += ['--short-ok', s['short_ok']]
if form['findings']:
    (d / 'f.json').write_text(json.dumps(form['findings'], ensure_ascii=False), 'utf-8'); cmd += ['--reader-findings', str(d / 'f.json')]
for t in s['tells']:
    cmd += ['--tells', t]
sys.exit(subprocess.run(cmd).returncode)
