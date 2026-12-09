"""Python model of th_map (scope.c) and the Dark/Ghost colour tables, used by verify_ghost.py."""
def th_rgb(c,k): return tuple(x*k//255 for x in c)
def lerp(a,b,t): return tuple((a[i]*(255-t)+b[i]*t)//255 for i in range(3))
BK={'blue':0}   # Ghost: last background mapped was the blue class (firmware S->bkblue)
def mapc(c,t,bgp):
    gh=t.get('ghost')
    r,g,b=c; mx=max(c); mn=min(c)
    if mx-mn<40 or (mx-mn)*3<mx:
        L=(r*77+g*150+b*29)>>8
        if bgp and gh: BK['blue']=0
        return th_rgb(t['bg'] if (gh and BK['blue']) else t['hi'],255) if (not bgp and L>=245) else lerp(t['fg'],t['bg'],L)
    if b==mx: k=1 if g*8>b*5 else 0
    elif g==mx: k=4 if r*8>g*5 else 2
    else: k=4 if g*8>r*5 else 3
    if bgp and gh: BK['blue']=int(k in (2,3))
    sc=255 if (gh and bgp and k in (2,3)) else (mx+255)//2
    return th_rgb((t['cb'] if bgp else t['cf'])[k],sc)
DARK=dict(bg=(14,16,20),fg=(215,220,228),hi=(235,240,250),cb=[(28,48,92),(30,36,48),(0,84,36),(118,0,0),(100,90,0)],cf=[(100,140,225),(0,130,170),(0,150,55),(200,40,40),(190,170,0)])
GHOST=dict(ghost=1,bg=(5,16,12),fg=(117,242,113),hi=(213,255,119),cb=[(5,16,12),(16,50,42),(117,242,113),(213,255,119),(86,100,30)],cf=[(117,242,113),(100,214,164),(148,253,124),(213,255,119),(213,255,119)])
CRIMSON=dict(ghost=1,bg=(18,4,4),fg=(240,80,70),hi=(255,190,130),cb=[(18,4,4),(66,14,14),(240,80,70),(255,190,130),(120,60,20)],cf=[(240,80,70),(255,120,92),(255,150,110),(255,190,130),(255,190,130)])
