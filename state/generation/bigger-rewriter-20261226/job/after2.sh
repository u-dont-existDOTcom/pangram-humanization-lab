# the passages first: number 47 writes them, the bigger detector reads them; then the bigger detector on 47's whole texts and short passages of noon, then the small ones.   bash after2.sh
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false VLLM_NO_USAGE_STATS=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
big() { DET_MODEL=Qwen/Qwen3-4B-Base python det.py score out/big $1 out/many/$2-big.json 2>/dev/null | tail -1; }
/root/v/bin/python gen.py /root/m47 tests-pass.json out/many/pass-m47.json 32 778 2>&1 | grep WRITTEN; echo "PASS47 WRITTEN"
python steps2.py flat out/many/pass-m47.json /tmp/p47.json; big /tmp/p47.json pass-m47; echo "PASS47 BIG"
for f in short-m47 m47; do python steps2.py flat out/many/$f.json /tmp/x.json; big /tmp/x.json $f; done; echo "M47 BIG"
for d in det0 e41 e42 e43 e44 e45 e46; do python det.py score out/$d /tmp/p47.json out/many/pass-m47-$d.json 2>/dev/null | tail -1; done; echo "AFTER2 DONE"
