"""Read-only checks on the restricted x64 PE. Run with python3 check_pe.py Smooth-Preview.exe."""
import sys,struct,hashlib
from pathlib import Path
from xml.etree import ElementTree as ET
b=Path(sys.argv[1]).read_bytes()
def u16(p):return struct.unpack_from('<H',b,p)[0]
def u32(p):return struct.unpack_from('<I',b,p)[0]
def need(val,label):
 if not val:raise SystemExit('FAIL '+label)
 print('PASS '+label)
print('bytes',len(b),'SHA-256',hashlib.sha256(b).hexdigest())
pe=u32(60)
opt=pe+24
need(b[:2]==b'MZ' and b[pe:pe+4]==b'PE\0\0' and u16(pe+4)==0x8664 and u16(opt)==0x20b and not u16(pe+22)&0x2000,'AMD64 PE32+ executable')
need(u16(opt+68)==2,'Windows GUI')
flags=u16(opt+70)
print('DllCharacteristics',hex(flags))
need(flags & 0x160 ==0x160,'ASLR, high entropy VA and NX flags')
def directory(idx):return struct.unpack_from('<II',b,opt+112+8*idx)
print('Embedded certificate table',directory(4))
sects=[]
for n in range(u16(pe+6)):
 base=opt+u16(pe+20)+n*40
 name=b[base:base+8].rstrip(b'\0').decode()
 print(name,hex(u32(base+36)),u32(base+16))
 sects.append((u32(base+12),u32(base+16),u32(base+20),u32(base+36)))
need(not any(flags & 0xa0000000 ==0xa0000000 for _,_,_,flags in sects),'No section marked writable and executable')
def offset(addr):
 for start,size,off,flags in sects:
  if start<=addr<start+size:return off+addr-start
 raise ValueError(hex(addr))
need(directory(5)[1]>0,'Base relocations')
imp=offset(directory(1)[0]);libs=[]
while u32(imp+12):
 dll=offset(u32(imp+12));libs.append(b[dll:b.index(b'\0',dll)].decode().lower());imp+=20
print('Direct DLL imports',len(libs),sorted(libs))
extra=[x for x in libs if x.startswith(('libwinpthread','libstdc++','libc++','libunwind','libgcc','vcruntime','msvcp','libssp'))]
need(not extra,'No direct imports from common third-party toolchain DLLs '+str(extra))
print('Delay imports directory',directory(13))
root=offset(directory(2)[0]);res={}
def collect(rel,chain):
 idx=root+rel
 if len(chain)>3:raise ValueError('resource depth')
 for i in range(u16(idx+12)+u16(idx+14)):
  kind,child=struct.unpack_from('<II',b,idx+16+i*8)
  if child&0x80000000:collect(child&0x7fffffff,chain+[kind])
  else:
   val,size=struct.unpack_from('<II',b,root+child)
   pos=offset(val)
   res.setdefault((chain+[kind])[0],[]).append(b[pos:pos+size])
collect(0,[])
print('Resource entries',{k:len(v) for k,v in res.items()})
need(all(k in res for k in (3,14,16,24)),'Icon, icon group, version, manifest')
reference = sys.argv[2:]==['--reference']
label = 'Smooth (private privacy review 071)' if reference else 'Smooth Preview 0.7.1 (restricted)'
need(label.encode('utf-16-le') in res[16][0],label)
xml=ET.fromstring(res[24][0])
level=xml.find('.//{*}requestedExecutionLevel')
need(level is not None and level.get('level')=='asInvoker' and level.get('uiAccess')=='false','asInvoker and uiAccess=false')
need(xml.findtext('.//{*}dpiAwareness')=='PerMonitorV2','PerMonitorV2')
if not reference:need(b'Smooth Preview [--try' in b,'Preview help string')
print('No signature validation, antivirus analysis or Windows execution performed by this script.')
