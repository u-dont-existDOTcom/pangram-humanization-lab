# the product way: many tries at each test text, scored by every detector.   bash many.sh TRIES VERSION ...      also scores the texts Pangram has read (past.json)
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1; n=$1; shift; mkdir -p out/many
D="det0 e41 e42 e43 e44 e45 e46"; [ -e out/e47/heldout.json ] && D="$D e47"
for d in $D; do python det.py score out/$d past.json out/many/past-$d.json 2>/dev/null | tail -1; done
for v in $*; do /root/v/bin/python gen.py /root/$v tests-nb.json out/many/$v.json $n 777 2>&1 | grep WRITTEN; python steps2.py flat out/many/$v.json /tmp/many.json; for d in $D; do python det.py score out/$d /tmp/many.json out/many/$v-$d.json 2>/dev/null | tail -1; done; done
echo "MANY DONE"
