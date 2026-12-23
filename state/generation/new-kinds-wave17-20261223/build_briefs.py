#!/usr/bin/env python3
"""Builds wave 17's briefs from targets.json with scripts/wave_brief.py, version 2's options (--v1 --kind --form).
[[REAL1]] and [[REAL2]] stand for the two real pieces in subjects.json. They are filled in the browser tab, because most are under copyright."""
import hashlib, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[2] / 'scripts'))
from wave_brief import brief
FORM = {
 'N1': 'A methods section has short subheadings, is in the past tense, and gives the steps in the order they were done.',
 'N2': 'A profile of this kind is told in the third person in short paragraphs, with a few of the person\'s own words.',
 'N3': 'A review of this kind is running text with a verdict the reader can act on.',
 'N4': 'Release notes are grouped under short headings, with one change to an entry, each entry in a line or two.',
 'N5': 'A reply to a complaint is a letter: it speaks to the people who complained and answers their points.',
 'N6': 'Minutes keep the item numbers, record what was decided, who proposed and seconded, and who acts, in the past tense, and list the figures.',
 'N7': 'A grant summary is one or a few paragraphs of running text, in the future or present tense for work not done yet.',
 'N8': 'A lesson of this kind has a title that asks a question, short sections, and speaks to the child.',
 'N9': 'A product description is a few short paragraphs and then the figures as a list.',
 'N10': 'A FAQ is a list of questions as a member of the public would ask them, each with its answer straight after it.'}
if __name__ == '__main__':
    t = json.loads((H / 'targets.json').read_text('utf-8'))['packets']
    o = {k: brief(v, ['[[REAL1]]', '[[REAL2]]'], words=v['words'], piece=v['piece'], v1=True, kind=True, form=FORM[k]) for k, v in t.items()}
    (H / 'prompts.json').write_text(json.dumps(o, indent=1, ensure_ascii=False), 'utf-8')
    for k, v in o.items(): print(k, len(v), hashlib.sha256(v.encode()).hexdigest()[:16])
