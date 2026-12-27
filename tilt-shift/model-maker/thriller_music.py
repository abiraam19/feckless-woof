# The Model Maker: A minor, led by a broken four-note music-box tune that keeps landing on the wrong note
MO=((0,76),(1,72),(2,69),(3,68));RT=(33,29,26,28)
score(.0,2.98,1.5,(33,29),MO,.5);score(3.04,cA-.62,2,(28,),(),.5);braam(cA-.62,-9)
score(cA+.02,cB,1.2,RT,MO,.56);braam(cB+.02,-14);score(cB+.02,cB3-.04,1.9,RT,MO,.5)
score(cB3+.05,hit-.05,2.4,(33,32),(),.42);braam(hit,-7,27);score(hit+.5,cC-.46,2.2,(27,33),(),.5)
braam(cC,-13,26);score(cC,cC2-.02,2,(26,28),MO,.5);braam(cC2,-14,28);score(cC2,cD-.07,3,(28,29),(),.44)
score(cD+.04,cD2,1.4,RT,MO,.54);score(cD2,cE-.06,2.8,(26,27,28),(),.42)
score(cE+.08,off-.05,1.7,(33,29),MO,.5);strings(cE3,cF-.04,-22,(57,60,63),2,.02,2200,.5,1.5);score(cE3+.05,W('e4',5)-.1,1.8,(33,32,31),(),.52);score(W('e4',5)-.08,cF-.04,2.6,(29,),(),.44)
for j,(a,z) in enumerate(((cF,cF2-.04),(cF2,cF3-.04),(cF3,cG-.06))):braam(a,-9+j,29-j,2.2);score(a,z,2.6+.5*j,(29-j,),(),.44-.04*j)
score(cG+.12,rv,1.6,RT,MO,.56);score(rv,s1-.01,3.4,(28,29),(),.42);choir(rv,s1-.01,-17,(64,65,70),1.5,.01)
choir(cK+.05,lf,-27,(45,51,57),1.5,.2);piano(33,cK+.05,-20);piano(32,E('k1')+.1,-18);piano(27,E('k2')+.1,-16)
score(lf,cM-.44,4,(26,27,28,29),(),.40);choir(lf,cM-.44,-14,(62,63,68,69),2.5,.01)
braam(h,-1,26,3.6);braam(h+.02,-4,33,3.2);choir(h,h+3.6,-10,(50,56,57,62,63),.01,2);[drum(h+x,-4+v) for x,v in((0,4),(.36,0),(.72,1),(1.44,0),(2.16,-3))]
score(cZ+.02,mv,1.5,(33,29),MO,.5);braam(mv,-11,27,1.6);score(mv,end-1.18,3.4,(28,),(),.40);braam(end-1.13,-3,26,1.2);drum(end-1.13,0)
