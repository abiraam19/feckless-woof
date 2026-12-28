#!/bin/bash
# installs the voice engine and records script.py into dub/
cd "$(dirname "$0")"; which uv >/dev/null || pip install -q uv
[ -x /opt/tv/bin/python ] || { uv venv -q /opt/tv --python 3.12 && uv pip install -q -p /opt/tv/bin/python torch==2.8.0 torchaudio==2.8.0 torchcodec==0.7.0 transformers==4.57.3 voxcpm==2.0.3 faster-whisper==1.2.1 librosa soundfile onnxruntime scipy; }
echo INSTALLED
export OMP_WAIT_POLICY=ACTIVE HF_HUB_DISABLE_XET=1 MALLOC_MMAP_MAX_=0 MALLOC_TRIM_THRESHOLD_=8589934592 MALLOC_TOP_PAD_=268435456
/opt/tv/bin/python -c "from huggingface_hub import snapshot_download as s;s('openbmb/VoxCPM2',local_dir='/opt/vox',max_workers=8,ignore_patterns=['*.mp4','assets/*'])" && echo MODEL
/opt/tv/bin/python -u dub.py /opt/vox /tmp/none ${1:-fwd}
