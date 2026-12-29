"""Nine Glass Cubes (Waldorf Astoria Miami). The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('drop', 'Nine giant glass cubes. Stacked a thousand feet high. And not one of them lines up.'), ('real', 'This is real. It just topped out in downtown Miami, at one thousand forty nine feet.'), ('edge', 'But every cube hangs over the one below. The top one sticks out twenty five feet.'), ('fall', "Weight wants to go straight down. But at every edge, there's nothing underneath."), ('brace', 'So engineers hid giant diagonals inside. Each one is several floors tall. They catch the weight, and swing it back to the middle.'), ('wind', 'Then comes problem number two. Hurricanes. The wind shoves the whole stack, and the stack starts to sway.'), ('damper', 'So near the top goes a thousand tons of steel that swings the other way. The tower leans left, the steel goes right.'), ('done', 'Red turns to green. The weight has a path. And the wind has an opponent.'), ('end', "And that's how you build a tower out of")]
SAY={}
B='confident, warm, upbeat, cinematic storytelling'
STY=dict(drop='gripping, big, awestruck, excited',edge='tense, disbelief',fall='tense, suspenseful',brace='excited, revealing the trick',wind='urgent, dramatic',damper='amazed, building',done='triumphant',end='warm, building, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
