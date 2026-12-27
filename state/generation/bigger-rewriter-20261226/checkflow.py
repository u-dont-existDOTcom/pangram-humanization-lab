# Claude Haiku (command line, no API) lists what differs between each person's article and its AI version; saved as it goes.   VAST_KEY_FILE=... python3 checkall.py all-gemma all-mistral
import sys
names = sys.argv[1:]; sys.argv = ['x', 'run3b']; s = open('/home/joel/claude-work/hip-test/run3/pairsjudge.py').read(); exec(s[:s.index('# file by file')]); TH = int(os.environ.get("TH2", "24")); DD = R + '/out/direct/'
for m in [n for n in names if n != "all-mistral"]:
    while True:
        try:
            if w.ssh('[ -s /root/job/out/direct/%s.jsonl ] && echo yes' % m).stdout.decode().strip() == 'yes' and w.copy('@@:/root/job/out/direct/%s.jsonl' % m, DD, 600): break
        except Exception as e: r.log('could not look', repr(e)[:100])
        time.sleep(20)
    X = JL(DD + m + '.jsonl'); judge({x['id']: (x['human'], x['ai']) for x in X}, DD + 'j-%s.json' % m)
r.log('CHECKALL ENDED')
