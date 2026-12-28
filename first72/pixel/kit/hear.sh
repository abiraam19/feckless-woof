# writes down what a listener hears in the finished file: every line of the script must be there
S=${VOICE_ENV:-/tmp/claude-0/s/114017275567/scratchpad/tvenv}; ffmpeg -y -v error -i "$1" -ac 1 -ar 16000 /tmp/hear.wav
$S/bin/python -c "
import soundfile as sf
from faster_whisper import WhisperModel
x,_=sf.read('/tmp/hear.wav',dtype='float32')
for s in WhisperModel('small.en',compute_type='int8',cpu_threads=4).transcribe(x,beam_size=2)[0]:print(round(s.start,1),s.text)"
