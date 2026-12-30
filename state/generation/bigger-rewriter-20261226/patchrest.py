# the editor sees the rest of the article (loop90.py ask/askall, loop92.py pick), so that he doesn't order what stands elsewhere and names what is said twice.
#   units may carry v[0]['rest'] = {'1': text of section 1, ...} (sections that aren't written now) or {'around': text with [THE PLACE] in it} (a single place written anew)
HELP = '''
REST = """REST OF THE ARTICLE (it stands and stays. What is said there isn't missing here: never ask for it. If the ARTICLE below says again what the REST says, that is a fault: said again, it has to go, unless it is only taken up in a few words)
%s"""
def rest(R, k, f, M):
    q, n = k.rsplit('|', 1); Z = M[q]['sections']; r = R[k][0].get('rest') or {}
    if 'around' in r: return r['around']
    L = []; some = False
    for i, z in enumerate(Z, 1):
        if str(i) == n: L.append('[HERE STANDS THE SECTION BELOW]'); continue
        t = (((R.get('%s|%d' % (q, i)) or [{}])[0].get(f)) if f != 'raw' else None) or r.get(str(i))
        if t: L.append((z['heading'] + '\\n\\n' if i > 1 and z['heading'] else '') + t); some = True
    return '\\n\\n'.join(L) if some else ''
def withrest(s, R, k, f, M):
    t = rest(R, k, f, M); return s.replace('\\n\\nARTICLE\\n[1] ', '\\n\\n' + REST % t + '\\n\\nARTICLE\\n[1] ', 1) if t else s
def partof(R, k, M):
    if 'around' in (R[k][0].get('rest') or {}): return 'this is one place in it, written anew, so what the REST says or what belongs elsewhere isn\\'t missing'
'''
s = open('loop90.py').read()
if 'def withrest' not in s:
    a = "if __name__ == '__main__':\n"; assert s.count(a) == 1; s = s.replace(a, HELP + a)
    a = "A[k + ('~%d' % n if what == 'askall' else '')] = E % (part, src(sec(k)[0]), cutof(sec(k)[0]), '\\n\\n'.join('[%d] %s' % (i, x) for i, x in enumerate(par(v[0][sys.argv[3]]), 1)))"
    assert s.count(a) == 1; b = a.replace('E % (part,', 'withrest(E % (partof(R, k, M) or part,'); b = b + ", R, k, sys.argv[3], M)"; s = s.replace(a, b); open('loop90.py', 'w').write(s)
s = open('loop92.py').read()
if 'withrest' not in s:
    a = 'from loop90 import par, w, norm, js'; assert s.count(a) == 1; s = s.replace(a, a + ', withrest, partof')
    i = s.index('        if B: A[k] = PK % ('); j = s.index('\n', i); old = s[i:j]; assert old.endswith("'\\n\\n'.join(B))")
    new = old.replace("A[k] = PK % ('this is one section", "A[k] = withrest(PK % (partof(R, k, M) or ('this is one section").replace("else 'this is all of it', src(", "else 'this is all of it'), src(") + ', R, k, field, M)'; assert new != old; s = s.replace(old, new); open('loop92.py', 'w').write(s)
print('patched')
