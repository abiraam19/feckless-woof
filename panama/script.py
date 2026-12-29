"""Panama Canal reel. SAY respells names for the voice only; captions use the real spelling."""
REF='2-true-crime-host.wav'
S=[('hook',"How do you get a ship over a mountain? In Panama, the first answer was: dig. It ended in disaster."),
('dig',"In eighteen eighty-one, the French set out to cut a canal straight through, level with the sea. But one river ran right across the route. The Chagres. In the rainy season, it turned into a raging torrent."),
('fail',"Floods poured into the work. Rain pulled the hills back into the trench. Thousands of workers died, most of them from disease. Then the money ran out."),
('idea',"But one French engineer had seen it coming. Two years before the digging began, Godin de Lépinay had a different plan. Don't fight the river. Build a dam. Turn it into a lake, and lift the ships up to it. He was ignored."),
('lake',"About thirty years later, the Americans built almost exactly that. One huge dam. And the wild river became a calm lake, eighty-five feet above the sea."),
('lift',"So how do you lift a giant ship, without a single pump? It sails into a chamber. The gates close. Then lake water runs down through tunnels in the walls, and fills the chamber from below. In about ten minutes, the ship rises. Three steps up. Across the lake. Three steps down."),
('end',"The river that ruined the first canal now lifts every ship that crosses. They didn't beat the river. They put it to work.")]
SAY={'Chagres':'Chah-gress','Godin de Lépinay':'Go-dan de Lay-pee-nay'}
STY=dict(hook='intrigued, bright, storytelling',fail='serious but warm, storytelling, natural pauses',lift='excited, friendly, upbeat, explaining, natural pauses',end='amazed, warm, landing it')
PASS=[(i,REF,STY.get(i,'positive, friendly, upbeat, storytelling, natural pauses'),[(i,x)]) for i,x in S]
