#!/usr/bin/env python3
"""Writes TEXTS.md for a wave: the checked texts as readable Markdown, each with its result and link.

wave_texts.py WAVE_DIR TITLES.json [--batch web-batch-1.json] [--results results.json]     TITLES.json: {id: "heading"}
Then mark by hand, in bold, the sentences that read AI where a text is mixed."""
import argparse, json, pathlib, re
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('wave'); p.add_argument('titles'); p.add_argument('--batch', default='web-batch-1.json'); p.add_argument('--results', default='results.json')
a = p.parse_args(); W = pathlib.Path(a.wave)
text = {k: t for k, t, h in json.loads((W / a.batch).read_text('utf-8'))}; res = {r['id']: r for r in json.loads((W / a.results).read_text('utf-8'))}


def md(t):
    out = []
    for q in t.split('\n\n'):
        ls = [re.sub(r'([*_`<\[\]|])', r'\\\1', l) for l in q.split('\n')]
        out.append('> ' + '  \n> '.join(re.sub(r'^(\d+)([.)-])', r'\1\\\2', '\\' + l if l.startswith(('-', '+', '#')) else l) for l in ls))
    return '\n>\n'.join(out)


L = ['# The texts of this wave, as checked', '', 'All written by ChatGPT from notes the coordinator checked. [Results](RESULTS.md).', '']
for k, title in json.loads(pathlib.Path(a.titles).read_text('utf-8')).items():
    r = res[k]; pct = 100 - 100 * r['ai_likelihood']
    L += ['## %s: [%s%d%% Human](%s)' % (title, '' if pct in (0, 100) else 'about ', round(pct), r['link']), '', md(text[k]), '']
(W / 'TEXTS.md').write_text('\n'.join(L), 'utf-8')
