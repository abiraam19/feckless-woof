"""The Planet Hiding in Las Vegas. The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('earth',"Planet Earth. Now fall with me. Through the clouds, over the desert, and down into the lights of Las Vegas."),
('strip',"This is the Strip. Over four miles of giant hotels. And right behind them sits something that looks like it landed from space."),
('sphere',"This is Sphere. Three hundred and sixty-six feet tall. Put the Statue of Liberty beside it, base and all, and Sphere still wins."),
('where',"It's one block east of the Strip, behind the Venetian, and a footbridge walks you straight there."),
('wheel',"So where do you see it best? Ride the High Roller, and it's less than half a mile away."),
('eiffel',"From the top of the Eiffel Tower, the Vegas one, it glows right over the rooftops."),
('strat',"From the Strat, almost two miles north, it's a glowing marble on the floor of the city."),
('free',"And for free? Just stand on Sands Avenue. About a thousand feet away, it fills the sky."),
('apart',"Now, let's pull it apart."),
('skin',"The outer skin is a steel web, wearing one point two million lights. Each one is about the size of a hockey puck."),
('breathe',"And it breathes. In the desert heat, its waistline can change by up to three feet in a single day."),
('gap',"So engineers never let it touch the theater inside. It's a giant shell, wrapped around a separate building."),
('dome',"Inside that is a dome. Thirty-two steel trusses, about a hundred tons each, all locked together by one ring at the top."),
('concrete',"Then they poured ten inches of concrete over it. That's about ten thousand tons, sitting above your head."),
('screen',"Under it hangs the star of the show. A screen almost the size of three football fields, wrapping up, over, and around you."),
('sound',"And behind that screen hide nearly sixteen hundred speaker panels, aiming sound right at your seat."),
('seats',"So sit down. More than seventeen thousand people around you. The lights go out, and the walls disappear."),
('concert',"At a concert, the band plays under a sky that dances with them."),
('movie',"In a movie, the storm spins right over your head."),
('worlds',"One minute you're deep under the ocean. The next, you're drifting through space."),
('end',"And tonight, when the desert goes dark, a million lights wake up, and this building can become anything. Even")]
SAY={}
B='excited, warm, upbeat, fun, cinematic storytelling'
STY=dict(earth='wide-eyed, cinematic, excited',apart='playful, building excitement',seats='hushed, thrilled',end='awed, building, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
