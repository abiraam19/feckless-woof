# renders parts here, from the end, until the machines have delivered them
for p in 19 13 3 18 12 4 17 16; do q=$(printf %02d $p); (cd ..; git fetch -q origin claude/isometric-infographic; git ls-tree -r FETCH_HEAD --name-only | grep -q "station/parts/s$q.mp4") && continue
read a b < <(python3 -c "import json;o=json.load(open('out/cuts.json'));print(o[$p],o[$p+1])"); node range.cjs $a $b /tmp/all; bash enc.sh $p; done
