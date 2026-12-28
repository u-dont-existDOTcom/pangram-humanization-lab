# twelve new AI drafts on subjects that nothing was tuned on, as a user would ask for them: half by GPT (codex command line), half by Claude Sonnet, both on Joel's plans; test inputs only, never training.   python3 fresh60.py
import json, os, re, concurrent.futures as cf
import ccheck as c
GPT = os.environ.get('GPT', 'codex:gpt-6.3')
A = {'H01': ('gpt', 'Write a blog post of about 650 words on how a complete beginner can train for a first 5K run.'),
 'H02': ('claude', 'Write a blog post of about 650 words on why it pays to read aloud to young children, for parents.'),
 'H03': ('gpt', 'Write an article of about 700 words on how to negotiate the salary of a new job.'),
 'H04': ('claude', 'Write an article of about 700 words comparing renting and buying a home for a young couple.'),
 'H05': ('gpt', 'Write an article of about 650 words on how the bicycle changed everyday life, for a general audience.'),
 'H06': ('claude', 'Write a blog post of about 650 words on how to cut the electricity bill at home without renovating.'),
 'H07': ('gpt', 'Write a guide of about 1,200 words on how a small bakery can use social media to bring in customers.'),
 'H08': ('claude', 'Write an article of about 1,200 words on why wild plants and animals matter in cities and what cities can do for them.'),
 'H09': ('gpt', 'Write a guide of about 1,200 words on writing a cover letter that gets read.'),
 'H10': ('claude', 'Write a guide of about 1,200 words on flying with a toddler, for parents.'),
 'H11': ('gpt', 'Write an explainer of about 1,200 words on what causes inflation, for readers without a background in economics.'),
 'H12': ('claude', 'Write a guide of about 1,200 words for homeowners who are thinking about solar panels on the roof.')}
def one(k):
    who, q = A[k]; p = q + ' Reply with the article only.'
    for _ in range(3):
        t = c.ask(GPT if who == 'gpt' else 'claude-sonnet-5-6', p).strip()
        if len(t.split()) > 400: break
    return k, dict(by=GPT if who == 'gpt' else 'claude-sonnet-5-6', request=q, text=t)
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(6) as ex: R = dict(ex.map(one, A))
    json.dump(R, open('fresh60.json', 'w'), ensure_ascii=False, indent=1)
    with open('job61/fresh60.jsonl', 'w') as f: [f.write(json.dumps(dict(id=k, text=x['text']), ensure_ascii=False) + '\n') for k, x in R.items()]
    for k, x in R.items(): print(k, x['by'], len(x['text'].split()), x['text'][:90].replace('\n', ' / '))
