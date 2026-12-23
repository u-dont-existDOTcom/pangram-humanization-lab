#!/usr/bin/env python3
"""Builds one writer's brief for a genre wave, in the wording wave 7 used.

wave_brief.py PACKET.json OUT.txt [--real FILE ...] [--describe-program] [--words "300 to 350"] [--piece "a section of a working manual"] [--v1] [--kind] [--form "TEXT"] [--corpus FILE]
PACKET.json: {"scope": ..., "reader": ..., "facts": {"F01": ...}, "limits": ...}
--real FILE: a real manual passage on another subject that read Human (repeatable, in order).
--describe-program: adds wave 7's stage C instruction for command references.
--kind: says the --real files are pieces of the same kind (recipe, guidance) rather than manual passages, and to follow their form.
--form TEXT: says in so many words what form the piece has, in place of leaving it to the writer.
--v1: adds the sentence on cases that docs/WRITING-METHOD-V1.md asks for (waves 8 to 11).
It prints the brief's SHA-256. Keep built briefs that quote the GNU manual out of this public repository."""
import argparse, hashlib, json, pathlib
HOW = """How to write this one. Describe what the program does, with the program as the one acting: what it reads, what it compares, what it prints, what it does when something is missing. Start with the general behaviour, then add what narrows or qualifies it. Where the behaviour could catch a user out, say so there, with the reason. Give each option an entry of its own that can be read alone: the option, then a short order saying what it makes the program do, then its conditions. If a condition holds for two options, say it under both. Don't organise the section by what the reader may want to do.
"""
CASES = "Where one thing depends on another, give each case and what happens in it. Don't announce that it depends.\n"
CORPUS = pathlib.Path(__file__).resolve().parent.parent / 'state/generation/OWNER-ALIGNED-TRANSFORMATION-CORPUS-v1.json'


def brief(t, real=(), describe=False, corpus=CORPUS, words='300 to 350', piece='a section of a working manual', v1=False, kind=False, form=''):
    c = json.loads(pathlib.Path(corpus).read_text('utf-8')); ep = {e.get('id'): e for e in c.get('episodes', c)}
    L = ["This is an isolated test prompt. Do not load saved instructions, memory or repositories, and do not search the web. Everything you need is here.\n",
         "Write %s, about %s words, for this reader. It will be labelled as written by a model.\n" % (piece, words),
         "Subject: " + t['scope'], "Reader: " + t['reader'] + "\n",
         "Facts. Use every one, with its conditions and numbers, and add none:"] + ["%s. %s" % kv for kv in t['facts'].items()]
    L += ["\nLimits: " + t['limits'] + "\n",
          (form + ' You decide the order. The reader' if form else "You decide the order, the headings if any, and what belongs in a list, a step or a paragraph. The reader")+" has to be able to %s from it. The facts above are notes; write the section in your own sentences.\n" % ('do the job' if 'manual' in piece else 'do or understand what it is for')]
    if v1:
        L.append(CASES)
    if describe:
        L.append(HOW)
    L.append("Two corrections an editor made to earlier drafts on other subjects. In each, compare the draft with his version and see how his sentences carry the connections. Don't reuse his words.\n")
    for i, k in enumerate(('genre-owner-norwick-20261222', 'genre-owner-abstract-20261221'), 1):
        L.append("Correction %d, draft:\n%s\n\nCorrection %d, his version:\n%s\n" % (i, ep[k]['model_before'], i, ep[k]['owner_aligned_after']))
    if real and kind:
        L.append("Two real published pieces of the same kind on other subjects, written by people who do this for a living. Read them for how such pieces are actually written: the form they take, what they spell out and what they leave to the reader, what they leave out, how long the sentences run and how they're put together. Yours should be the same kind of thing. Don't reuse their facts or their subject, and don't imitate their mistakes.\n")
        for i, r in enumerate(real, 1):
            L.append("Real piece %d:\n%s\n" % (i, r))
    elif real:
        L.append("Two passages from real manuals on other subjects, written by people who knew the work. Read them for how such manuals are actually written: what the writer stops to explain and what he leaves plain, what he warns about and where, how he goes from one thing to the next, how long his sentences run. Don't reuse their words or facts, and don't imitate their mistakes.\n")
        for i, r in enumerate(real, 1):
            L.append("Real manual passage %d:\n%s\n" % (i, r))
    L.append("Draft it, then read it once as the reader would, fix what would stop them, and give me the final section only, as plain text. After it, on a line of its own, write FACTS and list each fact number with the first few words of the sentence that carries it.")
    return '\n'.join(L)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('packet'); p.add_argument('out'); p.add_argument('--real', action='append', default=[]); p.add_argument('--describe-program', action='store_true'); p.add_argument('--words', default='300 to 350'); p.add_argument('--piece', default='a section of a working manual'); p.add_argument('--v1', action='store_true'); p.add_argument('--kind', action='store_true'); p.add_argument('--form', default=''); p.add_argument('--corpus', default=str(CORPUS))
    a = p.parse_args()
    b = brief(json.loads(pathlib.Path(a.packet).read_text('utf-8')), [pathlib.Path(r).read_text('utf-8') for r in a.real], a.describe_program, a.corpus, a.words, a.piece, a.v1, a.kind, a.form)
    pathlib.Path(a.out).write_text(b, 'utf-8'); print(hashlib.sha256(b.encode()).hexdigest(), len(b), 'characters')
