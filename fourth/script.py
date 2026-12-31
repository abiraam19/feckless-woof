"""The Fourth Island: a three-part thriller. Fiction; the ice figures use the standard load rule for clear ice, 50 x inches squared, in pounds."""
import os
REF='2-true-crime-host.wav'
E={1:[
('open',"Three islands. One hundred people on each. And in the middle, a fourth island, that nobody is allowed to visit.",'low, mysterious, gripping hook'),
('fence',"Because of what lives behind the fence.",'hushed, ominous'),
('dinos',"Brachiosaurs, as tall as a four story building. Triceratops, in a herd of twelve. And one Tyrannosaurus rex. Forty feet long, and nine tons.",'awed, building'),
('red',"The three islands never agreed on how to live next to that. Red built a wall. Twenty feet of timber, all the way around.",'confident, storytelling'),
('blue',"Blue dug down. Forty feet under the village, there's a bunker. Beds, water, and food for one hundred people.",'intrigued, storytelling'),
('gold',"And Gold went up. They live in the treetops, sixty feet off the ground, on rope bridges.",'bright, warm wonder'),
('peace',"And for eleven years, it works. The fence hums. The sea keeps everyone apart.",'calm, peaceful'),
('storm',"Then, one night at the end of August, a storm comes in.",'ominous, quiet'),
('bolt',"At two fourteen in the morning, lightning hits the power station. And the humming stops.",'tense, urgent'),
('dark',"Nobody on the three islands notices. But something on the fourth one does.",'whispering, chilling'),
('claw',"The raptors tested that fence every day. Always a different spot. Tonight, it doesn't bite back.",'tense, menacing'),
('swim',"Between them and Red, there's a hundred yards of open water. And everyone agreed on one thing. Raptors can't swim. Everyone was wrong.",'suspenseful, dark'),
('gate',"They don't attack the wall. They walk along it, until they find the one gate left open for the fishing boats. By sunrise, Red has lost nine people.",'urgent, grim'),
('warn',"Red lights the signal fire. Blue closes the hatch. Gold pulls up the ladders.",'urgent, rhythmic'),
('gap',"And on the fourth island, the rest of them walk out through the gap. One by one. And the last one takes her time.",'awed, slow dread'),
('beach',"She steps into the water, and the current pushes her back. So for now, the sea is holding.",'quiet, tense relief'),
('end',"But summer is almost over. And this far north, the sea doesn't stay water for long.",'low, chilling cliffhanger')],
2:[
('open',"Ninety one people left on Red. One hundred on Blue. One hundred on Gold. And the sea between them is getting cold.",'low, tense, gripping hook'),
('ice',"Ice has to be about four inches thick to hold a person. To hold a Tyrannosaurus, it needs about nineteen.",'clear, ominous'),
('leaves',"In October, the leaves come down. And on Gold, that's a problem. Because now, everything can see them. Including the ones that fly.",'uneasy, building'),
('fly',"Gold loses four people in one afternoon.",'grim, stunned'),
('work',"On Red, they double the wall. On Blue, they dig one level deeper.",'determined, steady'),
('snow',"And on the ninth of November, it snows.",'hushed, quiet'),
('one',"One inch of ice. The boats are stuck. Nobody can leave.",'tense, short'),
('four',"Four inches. The raptors come back. And this time, they don't have to swim.",'menacing'),
('nights',"Red holds them off for six nights. With spears, and fire, and no sleep.",'urgent, exhausted'),
('herd',"Then, at sixteen inches, the Triceratops cross. They aren't hunting. They're starving. And Red has the last hay in the north.",'awed, tense'),
('lean',"Twelve of them lean on the wall. Six tons each. And it was never built for that.",'tense, building dread'),
('run',"Sixty three people run. And there's only one place left to go. A hundred yards of open ice, to Blue.",'urgent, breathless'),
('hatch',"And Blue has a choice. A bunker built for one hundred. And sixty three more at the door.",'tense, weighing'),
('let',"They open it.",'quiet, moved'),
('sleep',"One hundred and sixty three people, forty feet down. It's warm. It's quiet. And for the first time in weeks, everyone sleeps.",'gentle, relieved'),
('scratch',"Until someone hears scratching. Not from above. From the side.",'whispering, terrified'),
('end',"The raptors never gave up on the hatch. They just started digging. And outside, the ice reaches nineteen inches.",'low, chilling cliffhanger')],
3:[
('open',"Nineteen inches of ice. And she takes her first step.",'low, chilling hook'),
('below',"Under Blue, the lowest wall breaks open. And the raptors come through, into the dark.",'urgent, terrified'),
('doors',"There are three steel doors between them, and one hundred and sixty three people. The first one lasts nine minutes.",'tense, urgent'),
('plan',"But Blue digs tunnels. And you don't dig tunnels without dynamite. Red has fishermen, who know where the ice is weak. And Gold can see everything, from sixty feet up.",'building, clever, hopeful'),
('agree',"Three islands that never agreed on anything, have one night to agree on this.",'determined, stirring'),
('out',"So they climb out. In the dark, in a blizzard. Forty people, dragging sleds across the ice.",'epic, tense'),
('drill',"One hundred and twenty holes, in one long line. And a stick of dynamite in every one.",'urgent, focused'),
('close',"But she's already halfway across. And the last ten holes aren't done.",'tense, dread'),
('lamp',"So a girl on Gold lights a lantern, and starts to swing it. And the Tyrannosaurus stops. And turns toward the light.",'hushed, awed'),
('time',"It buys them four minutes. They only need three.",'tense, thrilling'),
('boom',"The ice breaks from shore to shore. Ten feet. Then thirty. Then a hundred.",'explosive, triumphant'),
('flood',"And the sea goes straight down the tunnel that the raptors dug. The third door holds.",'dark, triumphant'),
('turn',"She stands at the edge for a long time. Then she turns around, and walks home.",'quiet, awed'),
('spring',"In April, the snow melts. And the fence hums again.",'warm, relieved'),
('count',"Out of three hundred people, two hundred and forty four are alive.",'moved, solemn'),
('after',"Red doesn't rebuild the wall. Blue leaves the hatch open. And Gold lets down the ladders.",'warm, heartfelt'),
('end',"And on the fourth island, she still comes down to the beach. Every night. Waiting for winter.",'low, haunting, chilling final line')]}
EP=int(os.environ.get('EP','0'))
S=[(f'e{e}_{i}',x,s) for e in E for i,x,s in E[e] if EP in(0,e)]
SAY={}
PASS=[(i,REF,s,[(i,x)]) for i,x,s in S]
if __name__=='__main__':
    for e in E:print(e,sum(len(x.split()) for _,x,_ in E[e]))
