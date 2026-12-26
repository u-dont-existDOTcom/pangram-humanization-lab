# everything goes on by itself once there is credit again: Vast (both machines started, the 14B training and the detector's training begun again) and OpenAI (notes.py and aiside.py go on where they stopped).   VAST_KEY_FILE=... OPENAI_KEY_FILE=... python3 resume.py
import json, os, subprocess as sp, sys, time
H = '/home/joel/claude-work/hip-test/'; sys.path[:0] = [H + 'pairs/gpu', H + 'pairs']; import rent as r, ai
A, B = 68038314, 68122060; T = '/mnt/hdd/home/joel/claude-train/'; vast = opena = False; t0 = time.time(); log = r.log
unit = lambda n, c: sp.run(['systemd-run', '--user', '--unit=' + n, '-p', 'MemoryMax=2G', '--collect', '--setenv=OPENAI_KEY_FILE=' + os.environ['OPENAI_KEY_FILE'], '--setenv=LIMIT_USD=250', 'bash', '-c', c], capture_output=True, text=True).stderr.strip()[-120:]
def up(i, res):
    r.api('PUT', 'instances/%d/' % i, dict(state='running')); w = r.Way(i, T + res)
    for _ in range(60):
        time.sleep(15)
        if w.find(): return w
    raise RuntimeError('machine %d does not come up' % i)
while time.time() - t0 < 3 * 86400 and not (vast and opena):
    if not vast:
        try:
            c = r.api('GET', 'users/current').get('credit') or 0
            if c >= 4:
                log('Vast credit $%.2f, starting the machines' % c); w = up(B, 'run3'); w.copy(H + 'run3/job/train.py', '@@:/root/job/train.py', 120); w.copy(H + 'run3/job/job.sh', '@@:/root/job/job.sh', 120)
                w.ssh('cd /root/job; mv job.log job-1.log.old; (setsid nohup bash job.sh > job.log 2>&1 < /dev/null &)'); log('14B training begun again')
                w = up(A, 'run2'); w.copy(H + 'run3/job/g.sh', '@@:/root/job/g.sh', 120); w.ssh('cd /root/job; mv g.log g-1.log.old; (setsid nohup bash g.sh > g.log 2>&1 < /dev/null &)'); log('detector training begun again'); vast = True
        except Exception as e: log('Vast, not yet:', repr(e)[:160])
    if not opena:
        try:
            ai.req('chat/completions', dict(model='gpt-6-luna', messages=[dict(role='user', content='Say yes.')], max_completion_tokens=5, reasoning_effort='none')); log('OpenAI answers again')
            log(unit('notes-b', 'exec python3 -u %srun3/notes.py %srun3/people.jsonl %srun3/notes-pairs.jsonl 0 30 >> %srun3/notes.log 2>&1' % (H, H, H, H))); log(unit('aiside-b', 'exec python3 -u %srun3/aiside.py %srun3/notes-pairs.jsonl %srun3/aiside.jsonl 12000 40 >> %srun3/aiside.log 2>&1' % (H, H, H, H))); opena = True
        except Exception as e:
            if 'no credits' not in str(e) and 'quota' not in str(e): log('OpenAI, not yet:', str(e)[:120].replace('\n', ' '))
    if not (vast and opena): time.sleep(120)
log('RESUMED' if vast and opena else 'gave up after three days')
