"""What If You Could Drive to the Moon? The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('open',"If you want to drive to the Moon, the road runs out on top of a mountain, and you've still got about 239,000 miles to go."),
('tower',"So you build a tower. But you'd have to stack about 460,000 Burj Khalifas. And the one on the bottom is having a terrible day."),
('hang',"So you cheat. You don't stand the road on Earth. You hang it from the Moon."),
('paper',"That sounds ridiculous. But in 2019, two astronomers worked out that a cable like that could be made from materials we already have."),
('spin',"But Earth is spinning underneath it, at about a thousand miles an hour. So your road stops 22,000 miles up, and you take a rocket to the on-ramp."),
('joint',"And the Moon won't sit still either. Every month, it moves about 26,000 miles closer, and then farther away. So your road needs an expansion joint that's longer than a trip around the Earth."),
('air',"Now you're in space, with nothing to breathe. So you seal the road in a tube, and fill it with air. But that air pushes out with about a ton on every square foot. So you wrap it in steel, like a very long soda can."),
('junk',"Then there's the space junk. It can hit you ten times faster than a bullet. But the Space Station already solved that. A thin metal bumper smashes it to dust, before it reaches the wall."),
('grip',"But there's almost no gravity out here, so your tires can't grip. So you lock the wheels onto a rail, like a roller coaster."),
('float',"About 200,000 miles in, the pull of Earth and the Moon cancels out. So everything floats. Including your fries."),
('slow',"And at 65 miles an hour, it still takes four and a half months. With no exits."),
('sled',"So you stop driving, one last time. There's no air outside to slow you down. So you park on a magnetic sled, and ride the outside of the tube, at 3,000 miles an hour."),
('days',"Three days later, you're there. That's about as long as Apollo took."),
('made',"A road that hangs from the Moon, a giant expansion joint, and a magnetic sled. You actually made it."),
('bump',"You hit the gas. And with one sixth of the gravity, every bump is a ramp."),
('park',"There are only three other cars up here, and nobody's moved them since 1972. And somehow, there's still nowhere to park."),
('end',"So you turn around, and drive all the way home. And next time,")]
SAY={'239,000':'two hundred thirty nine thousand','460,000':'four hundred sixty thousand','2019':'twenty nineteen','22,000':'twenty two thousand','26,000':'twenty six thousand','200,000':'two hundred thousand','3,000':'three thousand','1972':'nineteen seventy two',' 65 ':' sixty five '}
B='brisk, confident, dry deadpan humor, amused, fast-paced explainer'
STY=dict(open='brisk, confident hook, slightly amused',tower='brisk, deadpan funny',hang='sly, mischievous',paper='amused, impressed',spin='brisk, explaining, amused',float='playful, deadpan',slow='deadpan, resigned, funny',days='impressed, satisfied',made='proud, triumphant, amused',bump='excited, playful',park='deadpan, very dry, funny',end='resigned, amused, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
