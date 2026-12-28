# waits for a rented machine, then sends it the writer's adapter in many streams and the waiting prompts.   bash boot66.sh RUN LOGFILE
cd ~/claude-work/hip-test/run3; R=$1; L=$2
until grep -q "job started" $L; do sleep 4; done
timeout 40 python3 look3.py $R 'mkdir -p /root/job/n16 /root/job/q; cp /root/job/redesk.sh /root/redesk.sh'
timeout 60 python3 look3.py $R put /mnt/hdd/home/joel/claude-train/late18/n16/adapter_config.json /root/job/n16/adapter_config.json
timeout 60 python3 look3.py $R put job61/gen62.json /root/job/q/gen62.json
python3 upmany.py $R /mnt/hdd/home/joel/claude-train/late18/n16/adapter_model.safetensors /root/job/n16/adapter_model.safetensors 12
