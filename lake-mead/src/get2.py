import sys;from sat import *
if sys.argv[1]=='new':grab([(i,f'{S}{t}/2026/10/S2B_11{t2}_20261016_{1 if t=="PV" else 0}_L2A/{b}.tif') for t,t2 in(('QA','SQA'),('QV','SQV'),('PA','SPA'),('PV','SPV')) for i,b in enumerate(('B04','B03','B02'))],'new',2000,(150,250,250),(4200,3600,3200))
else:
    n=sys.argv[1];grab([(i,f'{G}{n}/{n}_B{b}.TIF') for i,b in enumerate((3,2,1))],'old_'+n[17:25],2000,(28,30,48),(165,150,160))
