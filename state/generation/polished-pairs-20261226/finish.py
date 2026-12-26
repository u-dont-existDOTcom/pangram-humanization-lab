# waits for the bigger detector, brings it and its scores home and gives the machine back, at 14:10 UTC at the latest.   python3 finish.py ID
import calendar, sys, time
sys.path.insert(0, '/home/joel/claude-work/hip-test/pairs/gpu'); import rent as r
iid = int(sys.argv[1]); R = '/mnt/hdd/home/joel/claude-train/run2'; w = r.Way(iid, R); i = r.api('GET', 'instances/%d/?owner=me' % iid)['instances']; t0 = i['start_date']; rate = i['dph_total']; end = calendar.timegm((2026, 12, 26, 14, 10, 0)); last = 0
try:
    while time.time() < end:
        time.sleep(30)
        try: s = w.ssh('tail -c 400 /root/job/big.log').stdout.decode('utf-8', 'replace')
        except Exception as e: r.log('could not look', repr(e)[:100]); continue
        if time.time() - last > 600: last = time.time(); r.log(s.strip().split('\n')[-1][:150], '$%.2f' % ((time.time() - t0) / 3600 * rate))
        if 'BIG DONE' in s: break
    r.log(s[-400:]); r.log('scores', w.copy('@@:/root/job/out/many/', R + '/out/many/', 600), 'log', w.copy('@@:/root/job/big.log', R + '/', 200), 'texts', w.copy('@@:/root/job/out/texts/', R + '/out/texts/', 300)); r.log('detector', w.copy('@@:/root/job/out/big/', R + '/out/big/', 900))
finally:
    r.give_back(iid, t0, rate); r.log('FINISH ENDED')
