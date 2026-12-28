REF='2-true-crime-host.wav'
S=[('hook',"Venice isn't floating. It's standing on a forest."),
('wood',"Builders drove wooden logs deep into the lagoon mud. Then came flat slabs of Istrian stone. Down there, the wood gets almost no oxygen. So instead of rotting away, it decays incredibly slowly, and can last for centuries."),
('city',"On top of that stone, a city rose. Brick walls. Arched bridges. Terracotta roofs. And where other cities have streets, Venice has water. Everything you see is resting on wood you never will."),
('tide',"But the sea keeps rising. That hard stone helps keep salt water out of the bricks. And when a storm surge comes, seventy-eight yellow gates rise from the seabed, and shut the sea out."),
('dusk',"Venice is still sinking, very slowly. But after a thousand years, the forest beneath it still holds.")]
STY=dict(hook='intrigued, bright, storytelling',dusk='warm, calm, proud, landing it')
PASS=[(i,REF,STY.get(i,'positive, friendly, upbeat, storytelling, natural pauses'),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S))
