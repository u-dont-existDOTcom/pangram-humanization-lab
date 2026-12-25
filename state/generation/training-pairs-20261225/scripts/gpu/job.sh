# what the rented machine does: A = our pairs on the bare model, B = our pairs on top of the published rewriter; then each writes the test texts
cd /root/job; export HF_HUB_DISABLE_TELEMETRY=1 HF_HOME=/root/hf TOKENIZERS_PARALLELISM=false PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True; mkdir -p out/texts
fail(){ echo "JOB FAILED at $1"; exit 1; }
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader; date -u
pip install -q "transformers>=4.57.6,<5" "peft>=0.19.1,<0.20" "trl>=1.4,<1.5" "datasets>=4.8.5,<5" "accelerate>=1.13,<1.14" safetensors hf_transfer || fail install
python - <<'P' || fail download
from huggingface_hub import snapshot_download as d
d('Qwen/Qwen3-4B-Base'); d('YixuanEvenXu/Qwen3-4B-Base-HIP-adapter',local_dir='/root/published')
P
python train.py --data train.jsonl --out out/a || fail train-a
python write.py out/a texts.json out/texts/a.json 4 || fail write-a
python train.py --data train.jsonl --out out/b --start /root/published || fail train-b
python write.py out/b texts.json out/texts/b.json 4 || fail write-b
(cd out && sha256sum a/adapter_model.safetensors b/adapter_model.safetensors > SHA256SUMS); date -u; echo "JOB DONE"
