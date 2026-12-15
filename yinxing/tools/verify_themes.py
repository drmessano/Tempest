"""Ghost theme check in the Unicorn emulator: run the firmware's own th_map for theme 3 (Ghost) and 1 (Dark)
and compare with the Python model used for the preview. usage: verify_themes.py IMG.bin scope_cave.sym"""
import sys
from unicorn import *
from unicorn.arm_const import *
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import theme_model as P
img=open(sys.argv[1],'rb').read(); B=0x4000
SYM={k:int(v,16) for k,v in (l.split() for l in open(sys.argv[2]))}
S=0x2001B000; STOP=0x7fff0; SP0=0x2001a000; THEME=219
mu=Uc(UC_ARCH_ARM,UC_MODE_THUMB); mu.mem_map(0,0x80000); mu.mem_write(B,img); mu.mem_map(0x1fff8000,0x38000)
def run(fn,args=()):
    for i,a in enumerate(args): mu.reg_write(UC_ARM_REG_R0+i,a)
    mu.reg_write(UC_ARM_REG_SP,SP0); mu.reg_write(UC_ARM_REG_LR,STOP|1); mu.emu_start(fn|1,STOP,count=400000)
    return mu.reg_read(UC_ARM_REG_R0)
mu.mem_write(S,(int(os.environ.get('SMAGIC','0x50430003'),16)).to_bytes(4,'little'))
stock=[(255,255,255),(0,0,0),(160,160,160),(30,80,200),(0,0,128),(0,174,239),(0,160,0),(224,0,0),(240,208,0),(80,80,200),(200,200,0)]
ok=True
for th,name,model in ((1,'Dark',P.DARK),(2,'Crimson',P.CRIMSON),(3,'Ghost',P.GHOST),(0,'Stock',None)):
    mu.mem_write(S+THEME,bytes([th]))
    for c in stock:
        for bgp in (0,1):
            v=run(SYM['th_map'],(0xFF000000|c[0]<<16|c[1]<<8|c[2],bgp))
            got=((v>>16)&255,(v>>8)&255,v&255)
            if model is None: exp=c; good=((v&0xFFFFFF)==(c[0]<<16|c[1]<<8|c[2]))
            else:
                e=P.mapc(c,model,bgp); exp=((e[0]&~7)|5,(e[1]&~3)|2,(e[2]&~7)|6); good=(got==exp)   # th_map ORs the signature into the low bits
            if not good: ok=False; print('MISMATCH',name,c,bgp,got,exp)
    print(('OK   ' if ok else 'FAIL '),name)
mu.mem_write(S+THEME,bytes([4])); v=run(SYM['th_map'],(0xFFFFFFFF,0)); print('theme 4 (invalid) leaves colour alone:',v==0xFFFFFFFF); ok&=(v==0xFFFFFFFF)
# Ghost: white text turns dark only straight after a green (RX) or red (TX) background
for TH,GM in ((3,P.GHOST),(2,P.CRIMSON)):
  mu.mem_write(S+THEME,bytes([TH]))
  def rgb(v): return ((v>>16)&255,(v>>8)&255,v&255)
  def near(a,b): return all(abs(x-y)<=8 for x,y in zip(a,b))
  W=0xFFFFFFFF
  for first,expect,label in (((0xFF0000FF,1),GM['hi'],'after blue bg (selected VFO): white text lime'),
                             ((0xFFC80000,1),GM['bg'],'after red (TX) bg: white text dark'),
                             ((0xFF00A000,1),GM['bg'] if TH==3 else GM['hi'],'after green (RX) bg: white text dark (Ghost) / bright red (Crimson)'),
                             ((0xFFFFFFFF,1),GM['hi'],'after white bg: white text lime')):
      run(SYM['th_map'],first); got=rgb(run(SYM['th_map'],(W,0)))
      good=near(got,expect); ok&=good; print(('OK   ' if good else 'FAIL '),label,got)
print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
