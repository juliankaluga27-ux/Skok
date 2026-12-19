import struct,uuid,plistlib,zipfile,io
from pathlib import Path
from PIL import Image
V=Path('VERSION').read_text().strip()
# Numer kompilacji rośnie z każdą wersją, także poprawkową (3.6 -> 9, 3.6.1 -> 361)
parts=[int(x) for x in V.split('.')]+[0]
BUILD=str(parts[0]+parts[1]) if len(V.split('.'))==2 else str(parts[0]*100+parts[1]*10+parts[2])
def pack(fmt,*args):return struct.pack('<'+fmt,*args)
def ints(*args):return pack('I'*len(args),*args)
def pad(s,k=8):return s+b'\0'*(-len(s)%k)
def cmd(n,b):
 b=pad(b,8 if wide else 4);return ints(n,len(b)+8)+b
def z(t):return t.encode()+b'\0'
def png(image):
 f=io.BytesIO();image.save(f,'PNG');return f.getvalue()
# iOS 11-13 nie zna UILaunchScreen; bez obrazow startowych aplikacja dostalaby czarne pasy na nowszych ekranach
LAUNCH=[(320,568,[2]),(375,667,[2]),(414,736,[3]),(375,812,[3]),(414,896,[2,3]),(390,844,[3]),(428,926,[3]),(768,1024,[1,2]),(834,1112,[2]),(834,1194,[2]),(1024,1366,[2])]
for wide in [False,True]:
 arch='aarch64' if wide else 'armv7'
 label='Modern-ARM64' if wide else 'Legacy-ARMv7'
 cpu,sub,base,w,q=(0x100000c,0,1<<32,8,'Q') if wide else (12,9,4096,4,'I')
 code=Path(arch+'.bin').read_bytes()
 ver=(11 if wide else 9)<<16
 sdk=(18 if wide else 9)<<16
 def seg(name,addr,size,off,length,prot,section='',pos=0,count=0):
  body=pack('16s'+q*4+'IIII',name.encode(),addr,size,off,length,prot,prot,int(bool(section)),0)
  if section:
   body+=pack('16s16s'+q*2,section.encode(),name.encode(),base+pos,count)+ints(pos,3 if wide else 2,0,0,0x80000400 if section=='__text' else 0,0,0)+(ints(0) if wide else b'')
  return cmd(25 if wide else 1,body)
 libs=['/usr/lib/libSystem.B.dylib','/usr/lib/libobjc.A.dylib']+['/System/Library/Frameworks/'+n+'.framework/'+n for n in ['UIKit','Foundation','WebKit','AVFoundation']]
 imports=[(2,s) for s in ['objc_getClass','sel_registerName','objc_msgSend','objc_allocateClassPair','class_addMethod','objc_registerClassPair']]+[(3,'UIApplicationMain')]+([] if wide else [(2,'objc_msgSend_stret')])+[(1,'dlsym')]
 bind=b'\x72\x00\x51';strings=b'\0';symbols=b''
 for ordinal,s in imports:
  name=z('_'+s)
  bind+=bytes([16+ordinal,64])+name+b'\x90'
  symbols+=pack('IBBH'+q,len(strings),1,0,ordinal<<8,0);strings+=name
 bind=pad(bind+b'\0')
 link=0xc000;st=link+len(bind);strtab=pad(strings);end=bind+symbols+strtab
 commands=[seg('__PAGEZERO',0,base,0,0,0),seg('__TEXT',base,0x8000,0,0x8000,5,'__text',0x4000,len(code)),seg('__DATA',base+0x8000,0x4000,0x8000,0x4000,3,'__data',0x8000,(len(imports)+5)*w),seg('__LINKEDIT',base+link,0x4000,link,len(end),1),
 cmd(0x80000022,ints(0,0,link,len(bind),0,0,0,0,0,0)),cmd(2,ints(st,len(imports),st+len(symbols),len(strtab))),cmd(11,ints(0,0,0,0,0,len(imports),*([0]*12))),
 cmd(14,ints(12)+z('/usr/lib/dyld')),cmd(27,uuid.uuid4().bytes),cmd(37,ints(ver,sdk)),cmd(0x80000028,pack('QQ',0x4000,0))]
 commands.extend(cmd(12,ints(24,2,65536,65536)+z(l)) for l in libs)
 body=b''.join(commands)
 head=ints(0xfeedfacf if wide else 0xfeedface,cpu,sub,2,len(commands),len(body),0x200085)+(ints(0) if wide else b'')
 binary=(head+body).ljust(0x4000,b'\0')+code
 binary=binary.ljust(link,b'\0')+end
 Path(arch+'.macho').write_bytes(binary)
 info=dict(CFBundleIdentifier='pl.skok.nauka.'+('modern' if wide else 'legacy'),CFBundleName='Skok',CFBundleDisplayName='Skok',CFBundleExecutable='Skok',CFBundleVersion=BUILD,CFBundleShortVersionString=V,CFBundleDevelopmentRegion='pl',CFBundleInfoDictionaryVersion='6.0',CFBundlePackageType='APPL',CFBundleSupportedPlatforms=['iPhoneOS'],LSRequiresIPhoneOS=True,MinimumOSVersion='11.0' if wide else '9.0',UIDeviceFamily=[1,2],UIRequiredDeviceCapabilities=['arm64' if wide else 'armv7'],UIStatusBarHidden=True,UIViewControllerBasedStatusBarAppearance=False,UISupportedInterfaceOrientations=['UIInterfaceOrientationPortrait','UIInterfaceOrientationLandscapeLeft','UIInterfaceOrientationLandscapeRight'],**{'UISupportedInterfaceOrientations~ipad':['UIInterfaceOrientationPortrait','UIInterfaceOrientationPortraitUpsideDown','UIInterfaceOrientationLandscapeLeft','UIInterfaceOrientationLandscapeRight']},UIFileSharingEnabled=True,LSSupportsOpeningDocumentsInPlace=True,CFBundleIconFiles=['Icon60','Icon76'])
 if wide:info['UILaunchScreen']={};info['UILaunchImages']=[dict(UILaunchImageName='Launch-%dx%d'%(w_,h_),UILaunchImageSize='{%d, %d}'%(w_,h_),UILaunchImageOrientation='Portrait',UILaunchImageMinimumOSVersion='11.0') for w_,h_,_ in LAUNCH]
 else:info['UIRequiresFullScreen']=True
 with zipfile.ZipFile('Skok-'+V+'-'+label+'-unsigned.ipa','w',8) as f:
  def add(name,data,mode=0o644):
   i=zipfile.ZipInfo('Payload/Skok.app/'+name);i.external_attr=(0o100000|mode)<<16;i.compress_type=8;f.writestr(i,data)
  add('Skok',binary,0o755);add('Info.plist',plistlib.dumps(info));add('index.html',Path('index.html').read_bytes())
  for mp3 in sorted(Path('audio').glob('en-*.mp3')):add(str(mp3),mp3.read_bytes())
  for name,n in [('60@2x',120),('60@3x',180),('76',76),('76@2x',152),('83.5@2x',167)]:
   add('Icon'+name+'.png',png(Image.open('icon.png').convert('RGB').resize((n,n),Image.Resampling.LANCZOS)))
  if wide:
   for w_,h_,scales in LAUNCH:
    for k in scales:add('Launch-%dx%d%s.png'%(w_,h_,'@%dx'%k if k>1 else ''),png(Image.new('RGB',(w_*k,h_*k),'#30286b')))
  if not wide:
   for name,size in [('Default@2x',(640,960)),('Default-568h@2x',(640,1136)),('Default-Portrait~ipad',(768,1024)),('Default-Landscape~ipad',(1024,768)),('Default-Portrait@2x~ipad',(1536,2048)),('Default-Landscape@2x~ipad',(2048,1536))]:
    add(name+'.png',png(Image.new('RGB',size,'#30286b')))
