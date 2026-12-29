# sheet.sh out scale tag times... : 4 pages at once
o=$1;s=$2;shift 2;n=$#;c=$(((n+3)/4));for i in 0 1 2 3;do a=("${@:$((i*c+1)):$c}");[ ${#a[@]} -gt 0 ]&&timeout 100 node look.cjs out/$o$i.jpg $s ${a[@]} & done;wait
python3 -I - $o <<'P'
import sys
from PIL import Image
D='/home/user/feckless-woof/station/out/'
I=[Image.open(D+f'{sys.argv[1]}{i}.jpg') for i in range(4)];o=Image.new('RGB',(I[0].width,sum(i.height for i in I)));y=0
for i in I:o.paste(i,(0,y));y+=i.height
o.resize((o.width*3//5,o.height*3//5)).save(D+sys.argv[1]+'.jpg')
P
