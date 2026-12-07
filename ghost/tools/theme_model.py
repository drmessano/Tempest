"""Python model of th_map (scope.c) and the Dark/Ghost colour tables, used by verify_ghost.py."""
def th_rgb(c,k): return tuple(x*k//255 for x in c)
def lerp(a,b,t): return tuple((a[i]*(255-t)+b[i]*t)//255 for i in range(3))
def mapc(c,t,bgp):
    r,g,b=c; mx=max(c); mn=min(c)
    if mx-mn<40 or (mx-mn)*3<mx:
        L=(r*77+g*150+b*29)>>8
        return th_rgb(t['hi'],255) if (not bgp and L>=245) else lerp(t['fg'],t['bg'],L)
    if b==mx: k=1 if g*8>b*5 else 0
    elif g==mx: k=4 if r*8>g*5 else 2
    else: k=4 if g*8>r*5 else 3
    return th_rgb((t['cb'] if bgp else t['cf'])[k],(mx+255)//2)
DARK=dict(bg=(14,16,20),fg=(215,220,228),hi=(235,240,250),cb=[(28,48,92),(30,36,48),(0,84,36),(118,0,0),(100,90,0)],cf=[(100,140,225),(0,130,170),(0,150,55),(200,40,40),(190,170,0)])
GHOST=dict(bg=(5,16,12),fg=(117,242,113),hi=(213,255,119),cb=[(28,84,64),(16,50,42),(38,104,56),(86,104,16),(86,100,30)],cf=[(117,242,113),(100,214,164),(148,253,124),(213,255,119),(213,255,119)])
