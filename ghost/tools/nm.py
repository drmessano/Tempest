import sys
from elftools.elf.elffile import ELFFile
f=ELFFile(open(sys.argv[-1],'rb'))
for s in f.get_section_by_name('.symtab').iter_symbols():
    if not s.name or s['st_info']['type'] in ('STT_SECTION','STT_FILE') or s['st_shndx'] in ('SHN_UNDEF','SHN_ABS'): continue
    sec=f.get_section(s['st_shndx']); fl=sec['sh_flags']
    c='t' if fl&4 else ('b' if sec['sh_type']=='SHT_NOBITS' else ('d' if fl&1 else 'r'))
    if fl&4==0 and fl&1==0: c='r'
    if s['st_info']['bind']=='STB_GLOBAL': c=c.upper()
    v=s['st_value']
    if s['st_info']['type']=='STT_FUNC': v&=~1
    print('%08x %s %s'%(v,c,s.name))
