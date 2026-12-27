#!/bin/bash
# drawing tools for a render machine
which uv ffmpeg; (sudo -n true 2>/dev/null; apt-get update -qq; apt-get install -y -qq libegl1 libgl1 libgomp1 ffmpeg) >/tmp/apt.log 2>&1
python3 -m venv ~/skv && ~/skv/bin/pip -q install skia-python numpy pillow fonttools soundfile && cd "$(git rev-parse --show-toplevel)/last-train" && ~/skv/bin/python -c "import cel;f=cel.Frame();print('drawing works')" && ffmpeg -version | head -1
