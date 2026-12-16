if mode.startswith("buste"):
 for j,a in enumerate((0,-47,165)):
  draw(mode+str(j),a,343,712,7,(0,217,14),2,800)
if mode.startswith("repos"):
 for j,a in enumerate((0,90,180)):
  draw(mode+str(j),a,896,1048,7,(0,420,12),2.6,899 if not j else 517)
if mode.startswith('bas'):
 for j,a in enumerate((0,-63,155)):
  draw(mode+str(j),a,641,903,7,(0,555,13),1,594)

if mode.startswith("art"):
 for j,a in enumerate((-15,-10)):
  draw(mode+str(j),a,895,1440,14,(-10,428,37),1.6,960,lens=104)
if mode.startswith("main"):
 for j,p in enumerate([grip,lft,(-60,179,11)]):
  draw(mode+str(j),-21 if j!=1 else -11,152 if j!=2 else 238,644,8,p,6,761)

