"""The Station Built Between Two Trains (Hatsushima, Japan). The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('open',"The last train leaves, and the clock starts. This little town in Japan needs a new train station before sunrise."),
('old',"The old one is made of wood, and it's stood here since 1948. A normal rebuild would take about two months."),
('idea',"So the railway tries something nobody has done before. Print the station somewhere else, and put it together in one night."),
('robot',"Five hundred miles away, a robot arm gets to work. It squeezes out wet mortar, like icing on a cake. Layer, on top of layer, on top of layer."),
('pieces',"Seven days later, there are four giant pieces. And every one of them is hollow."),
('fill',"So workers drop steel bars inside, and fill the gaps with concrete. Now it can stand up to an earthquake like a normal concrete house."),
('drive',"Four trucks carry the pieces across Japan, all the way to one tiny town square."),
('night',"March twenty-fifth, 2025. Three minutes to midnight. The last train is gone. Go."),
('lift',"A crane picks the first piece right off its truck, swings it over, and sets it down, inch by inch."),
('swap',"But the square is so small, only one truck fits at a time. One pulls out. The next one backs in."),
('stack',"Piece two. Piece three. And then the last one, the one that locks it all together."),
('inside',"Now pull it apart, and look inside. Printed mortar on the outside. Steel and concrete in the middle. A solid base under everything."),
('done',"Two hours. That's all it took to put the whole building up."),
('dawn',"By five in the morning, the crew is finished. And when the first train rolls in, there's a brand new station waiting."),
('why',"It even has oranges and silver fish on the walls, the pride of this town. And the railway says it cost about thirty percent less."),
('end',"Today, about five hundred people use it every day. And tonight, right on time,")]
SAY={}
B='confident, warm, upbeat, cinematic storytelling'
STY=dict(open='gripping, ticking tension, excited',idea='playful, building excitement',night='hushed, tense, then urgent',lift='careful, suspenseful',swap='energetic, urgent',stack='building, triumphant',done='amazed, delighted',dawn='warm, joyful',end='warm, building, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
