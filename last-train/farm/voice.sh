#!/bin/bash
# second voice machine: installs the voice engine and records the script from the end backwards. voice.sh <own branch>
cd "$(git rev-parse --show-toplevel)/last-train"; which uv || pip install -q uv; (apt-get update -qq; apt-get install -y -qq ffmpeg libsndfile1) >/tmp/apt.log 2>&1
uv venv -q /tmp/tv --python 3.12 && uv pip install -q -p /tmp/tv/bin/python torch==2.8.0 torchaudio==2.8.0 torchcodec==0.7.0 transformers==4.57.3 voxcpm==2.0.3 faster-whisper==1.2.1 librosa soundfile onnxruntime
export OMP_WAIT_POLICY=ACTIVE HF_HUB_DISABLE_XET=1 MALLOC_MMAP_MAX_=0 MALLOC_TRIM_THRESHOLD_=8589934592 MALLOC_TOP_PAD_=268435456
/tmp/tv/bin/python -c "from huggingface_hub import snapshot_download as s;s('openbmb/VoxCPM2',local_dir='/tmp/vox',max_workers=8,ignore_patterns=['*.mp4','assets/*'])"
PUSH=refs/heads/$1 /tmp/tv/bin/python dub.py /tmp/vox /tmp/none ${2:-rev}
