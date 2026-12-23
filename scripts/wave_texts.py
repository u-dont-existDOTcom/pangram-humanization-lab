#!/usr/bin/env python3
"""Writes a wave's checked texts as readable Markdown, each with its result and link, the stretches that read AI in bold.

wave_texts.py WAVE_DIR TITLES.json [--batch web-batch-1.json] [--results results.json] [--out TEXTS.md] [--bold]
TITLES.json: {id: "heading"}. --bold finds each AI window by its first words and marks it to the start of the next one."""
import argparse, json, pathlib, re
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('wave'); p.add_argument('titles'); p.add_argument('--batch', default='web-batch-1.json'); p.add_argument('--results', default='results.json'); p.add_argument('--out', default='TEXTS.md'); p.add_argument('--bold', action='store_true')
a = p.parse_args(); W = pathlib.Path(a.wave)
text = {k: t for k, t, h in json.loads((W / a.batch).read_text('utf-8'))}; res = {r['id']: r for r in json.loads((W / a.results).read_text('utf-8'))}


def md(t):
    out = []
    for q in t.split('\n\n'):
        ls = [re.sub(r'([*_`<\[\]|])', r'\\\1', l) for l in q.split('\n')]
        ls = [re.sub(r'^(\d+)([.)-])', r'\1\\\2', '\\' + l if l.startswith(('-', '+', '#')) else l) for l in ls]
        out.append('> ' + '  \n> '.join(re.sub('\x01(\\s*)(.*?)\x02', r'\1**\2**', l) for l in ls))
    return '\n>\n'.join(out)


def spans(t, windows):
    """Start of each window in the text, by its first words, in order."""
    words = [(m.group(), m.start()) for m in re.finditer(r'\S+', t)]; at = 0; found = []
    for w in windows:
        lab, first = w.split(' | ', 1); want = [x for x in first.split() if x != '/']
        i = next(i for i in range(at, len(words)) if all(i + j < len(words) and (words[i + j][0] == x or (j == len(want) - 1 and words[i + j][0].startswith(x))) for j, x in enumerate(want)))
        found.append((words[i][1], lab.startswith('AI'))); at = i + 1
    return found


def bold(t, windows):
    f = spans(t, windows); ends = [s for s, _ in f[1:]] + [len(t)]; out = t[:f[0][0]]
    for (s, ai), e in zip(f, ends):
        part = t[s:e]; tail = part[len(part.rstrip()):]
        out += ('\n'.join('\x01%s\x02' % l if l.strip() else l for l in part.rstrip().split('\n')) + tail) if ai else part
    return out


if __name__ == '__main__':
    L = ['# The texts of this wave, as checked', '', 'All written by ChatGPT from notes the coordinator checked. [Results](RESULTS.md).' + (' Sentences in bold are the ones that read AI.' if a.bold else ''), '']
    for k, title in json.loads(pathlib.Path(a.titles).read_text('utf-8')).items():
        r = res[k]; pct = 100 - 100 * r['ai_likelihood']
        L += ['## %s: [%s%d%% Human](%s)' % (title, '' if pct in (0, 100) else 'about ', round(pct), r['link']), '', md(bold(text[k], r['windows']) if a.bold else text[k]), '']
    (W / a.out).write_text('\n'.join(L), 'utf-8')
