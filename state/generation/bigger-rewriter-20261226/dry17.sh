# trial of the extra step on the laptop with stand-ins
cd ~/claude-work/hip-test/run3; D=/tmp/dry-job13; ls $D/n16 $D/n15 > /dev/null || exit 1; cp job17/* $D/; rm -f $D/out/texts/*17* $D/job.log; echo "JOB READY" > $D/job.log; mkdir -p $D/mn16
python3 - <<'E'
p = '/tmp/dry-job13/fake/vllm/__init__.py'; s = open(p).read()
if 'You work over the NOTES' not in s:
    a = "outputs=[C('clear: 8"; assert a in s
    s = s.replace(a, "outputs=[C('[1, 2] first thing 5 percent\\n[new] because it matters\\n' + '\\n'.join('[%d] point number %d stays' % (i, i) for i in range(3, 30)) + '\\nLEFT OUT\\n[40] general')] * getattr(sp, 'n', 1) if x[0]['content'].startswith('You work over the NOTES') else [C('clear: 8", 1); open(p, 'w').write(s)
E
sed "s#cd /root/job;#cd $D;#" job17/extra17.sh > $D/extra17.sh; cd $D && DRY=1 M=$D V=python3 PYTHONPATH=$D/fake PATH=$D/bin:$PATH timeout 60 bash extra17.sh; for f in p1 g15 g16; do tail -2 $f.log; done; ls -la out/texts | awk '{print $5,$9}' | grep "17\|p1"
