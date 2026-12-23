#!/usr/bin/env python3
"""Writes the control inputs and their frozen predictions. Run beside joel-articles' tools/humanization files.
prepare_controls.py INPUTS.json LEDGER.jsonl CALLS.json ; CALLS maps id -> [call, chance, what-and-where, diagnosis, [wording a model tends not to write]]."""
import json, pathlib, subprocess, sys
inputs, ledger, calls = map(pathlib.Path, sys.argv[1:4])
texts, calls = json.loads(inputs.read_text('utf-8')), json.loads(calls.read_text('utf-8'))
for k, (call, chance, where, why, tells) in calls.items():
    f = inputs.with_name(k + '.txt'); f.write_text(texts[k], encoding='utf-8')
    subprocess.run([sys.executable, 'pangram_ledger.py', 'predict', str(ledger), '--lineage', 'wave7-' + k, '--scope', 'section',
                    '--text', str(f), '--call', call, '--chance', str(chance), '--unchanged', where, '--diagnosis', why,
                    '--decides', 'Whether real pre-AI manuals of this kind read Human (PLAN.md, stage A)',
                    '--detector', 'pangram-api'] + [x for t in tells for x in ('--human-tells', t)], check=True)
