# trial of job 18 on the laptop with stand-ins
cd ~/claude-work/hip-test/run3; python3 - <<'E'
s = open('dry8.sh').read()
if 'SENSELESS: then' not in s:
    a = "outputs=[C('clear: 8\\nself: 1"; assert a in s
    s = s.replace(a, "outputs=[C('clear: 7\\nSENSELESS:\\n- none\\nUNSAFE:\\n- none\\nWRONG:\\n- text says a, draft says b\\nINVENTED:\\n- a person\\nMISSING:\\n- none') if 'SENSELESS: then' in x[0]['content'] else C('[{\"s\": 1, \"new\": \"New one.\", \"why\": \"w\"}]')] * (getattr(sp, 'n', 1) if 'SENSELESS: then' not in x[0]['content'] else 1) if ('SENSELESS: then' in x[0]['content'] or 'An article was written from the NOTES' in x[0]['content']) else [C('clear: 8\\nself: 1", 1)
    s = s.replace('for a in w8 zp1 zp2; do', 'for a in w8 zp1 zp2 n16; do', 1); open('dry8.sh', 'w').write(s); print('patched')
E
(for i in $(seq 90); do grep -q "JOB READY" /tmp/dry18.log 2>/dev/null && { mkdir -p /tmp/dry-job18/q; touch /tmp/dry-job18/q/STOP; break; }; sleep 1; done) &
rm -f /tmp/dry18.log; bash dry8.sh job18 > /tmp/dry18.log 2>&1; tail -40 /tmp/dry18.log
