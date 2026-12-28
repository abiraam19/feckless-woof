REF='2-true-crime-host.wav'
S=[('hook',"In nineteen fifty-nine, they started building this. One problem. Nobody knew how to build the roof."),
('idea',"It began as a sketch. Danish architect Jørn Utzon imagined white sails, rising over Sydney Harbour. His drawing won. But no one could turn those curves into a real building."),
('fail',"So the team tried one shape after another. Parabolas. Ellipses. But none of them gave builders pieces they could repeat. Years went by."),
('sphere',"Then, the breakthrough. What if every sail came from the same ball? Picture a sphere, almost five hundred feet wide. Slice out a triangle. Now another. Every sail on this roof is cut from that one shape."),
('repeat',"And that changed everything. Because on a sphere, the curve is the same everywhere. So the same molds could make piece after piece. A giant kit, made of concrete."),
('build',"Cranes lifted the ribs into place, piece by piece. A curved steel arch held each new one. And both halves of every sail rose together, side by side."),
('skin',"Then came the skin. More than a million tiles. Some glossy white, some matte cream, so the roof glows, instead of glaring."),
('end',"It opened ten years late, at fourteen times the budget. But the roof nobody could build is now the one everybody knows.")]
STY=dict(hook='intrigued, bright, storytelling',sphere='excited, building wonder, upbeat',end='warm, proud, smiling, landing it')
PASS=[(i,REF,STY.get(i,'positive, friendly, upbeat, storytelling, natural pauses'),[(i,x)]) for i,x in S]
if __name__=='__main__':print({i:len(x.split()) for i,x in S},sum(len(x.split()) for _,x in S))
