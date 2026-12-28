# Panama Canal reel, about 90 s. (id, narration)
LINES=[
("hook","How do you get a ship over a mountain? In Panama, the first answer was: dig. It ended in disaster."),
("dig","In eighteen eighty-one, the French set out to cut a canal straight through, level with the sea. But one river ran right across the route. The Chagres. In the rainy season, it could rise as much as thirty-five feet."),
("fail","Floods poured into the work. Rain pulled the hills back into the trench. Thousands of workers died, most of them from disease. Then the money ran out."),
("idea","But one French engineer had seen it coming. Two years before the digging began, Godin de Lépinay had a different plan. Don't fight the river. Dam it. Turn it into a lake, and lift the ships up to it. He was ignored."),
("lake","About thirty years later, the Americans built almost exactly that. One huge dam. And the wild river became a calm lake, eighty-five feet above the sea."),
("lift","So how do you lift a giant ship, without a single pump? It sails into a chamber. The gates close. Then lake water runs down through tunnels in the walls, and fills the chamber from below. In about ten minutes, the ship rises. Three steps up. Across the lake. Three steps down."),
("end","The river that ruined the first canal now lifts every ship that crosses. They didn't beat the river. They put it to work."),
]
if __name__=="__main__":
    n=0
    for i,t in LINES:w=len(t.split());n+=w;print(i,w,round(w/2.7,1))
    print(n,round(n/2.7+7,1))
