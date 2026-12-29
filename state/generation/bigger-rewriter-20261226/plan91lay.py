room = lambda r, y: 36 * len(y['notes']) + 14 * sum(r['extra'][j - 1] for j in y['notes'])
