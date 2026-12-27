cd /root/job; export HF_HOME=/root/hf VLLM_NO_USAGE_STATS=1 TOKENIZERS_PARALLELISM=false; V=/root/v/bin/python
until [ -e out/texts/extra3.txt ]; do sleep 2; done
$V judge9.py gen9.json out/texts/gen9.json out/texts/judge-gen9.json > j9.log 2>&1; grep -a ^JUDGED j9.log || tail -4 j9.log
$V judge9.py big8.json out/texts/big8.json out/texts/judge-big8.json > j8.log 2>&1; grep -a ^JUDGED j8.log || tail -4 j8.log; echo done > out/texts/extra4.txt
