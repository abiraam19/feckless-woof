"""The Railway That Floats (Seattle's Crosslake Connection). The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('open',"A train crosses a lake, on a bridge that floats. Seattle, March 2026. Nobody had ever done it before."),
('bridge',"This bridge is more than a mile long, and it has no legs. Eighteen hollow concrete pontoons hold it up. Fifty-two steel cables hold it still."),
('water',"But water moves. Every year, the lake rises and falls by two feet. Wind and waves push it, tilt it, and twist it."),
('rails',"And trains need the opposite. Two smooth steel lines, always the same width apart."),
('joint',"The trouble starts here, where solid ground ends, and the floating part begins."),
('bend',"Bend a rail sharply, and a train can jump off it. Bend it gently, and the train just rolls on."),
('idea',"So engineers gave the track a bridge of its own. They call it a track bridge. Let's build one."),
('wings',"First, the crew sets the steel wings. A curved platform, forty-three feet long, with a hinge at its heart."),
('bearings',"Next come the bearings. Each one rests in a shallow steel bowl. It can slide, and tilt, and it always settles back to the middle."),
('bars',"Then, seventeen steel bars go across, to carry the rails."),
('lay',"And last, the rails themselves, laid in one smooth line."),
('xray',"Now, look inside. A wave lifts the pontoon. The hinge turns. The bearings slide. And one sharp corner becomes a long, gentle curve."),
('eight',"Four joints. Two tracks. Eight track bridges."),
('test',"They tested two full-size ones in the Colorado desert first, with real trains, at fifty-five miles an hour."),
('weight',"A train here can weigh six hundred thousand pounds. So crews took gravel out of the pontoons to help them float, and squeezed the bridge tight with steel cables."),
('end',"Today, the lake still rises. The waves still push. And still, every few minutes,")]
SAY={}
B='confident, warm, upbeat, cinematic storytelling'
STY=dict(open='wide-eyed, gripping, excited',joint='hushed, building tension',idea='playful, building excitement',xray='awed, slow, amazed',test='energetic',end='warm, building, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
