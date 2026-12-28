V='2-true-crime-host.wav'; MOOD='positive, friendly, slightly upbeat, natural pauses'  # script approved
# start, end, id, narration
S=[
(0,9,'hook',"Twenty decks tall. Only thirty feet of it underwater. So why doesn't this thing fall over? Let's cut it open."),
(9,23,'size',"This is Icon of the Seas. Full, it holds nearly ten thousand people. And its famous tonnage? That isn't weight. It's space. Enough to fill about three hundred Olympic pools."),
(23,41,'power',"Down here, six engines run on natural gas. The biggest makes sixteen megawatts. That's about a hundred and sixty small cars, flat out. But they don't turn the propellers. They make electricity. Even their waste heat gets reused."),
(41,52,'pods',"That power feeds three giant pods under the stern. Each one spins all the way around. So the ship has no need for a rudder."),
(52,71,'water',"Now, a shower. About ninety-three percent of the fresh water is made on board. Seawater gets forced through a membrane, at over twenty times the pressure in a car tire. Water squeezes through. Almost all the salt stays behind."),
(71,83,'pearl',"See this giant pearl? It isn't just art. It's a hundred and seventy-five tons of steel, helping hold up the decks above. That's how they opened up this whole street."),
(83,92,'dome',"And that glass dome up front? Three hundred and sixty-three tons, lifted on in one piece. The lift took more than eighty hours."),
(92,113,'tip',"So, why doesn't it tip? Watch the hull. Lean it over, and the low side sinks deeper. The water's push moves to that side, and shoves it back up. And width is the secret. Double the width, and that effect gets four times stronger."),
(113,120,'end',"It's not balancing. The sea is holding it up. Would you live on it?")]
REF='2-true-crime-host.wav'
STY=dict(hook='curious, bright, upbeat, playful',size='cheerful, upbeat, amazed',tip='curious, warm, building excitement',end='warm, smiling, upbeat, inviting')
PASS=[(i,REF,STY.get(i,'positive, friendly, upbeat, enthusiastic, natural pauses'),[(i,x)]) for a,b,i,x in S]
if __name__=='__main__':
    t=0
    for a,b,i,x in S:
        n=len(x.split());t+=n;print(i,n,'words',round(n/(b-a)*60),'wpm')
    print(t,'total')
