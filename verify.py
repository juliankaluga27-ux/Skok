import unicorn as u,unicorn.arm_const as a,unicorn.arm64_const as b,lief,glob,zipfile,struct
for ipa in glob.glob('Skok-*.ipa'):
 f=zipfile.ZipFile(ipa);assert f.testzip() is None
 buf=f.read('Payload/Skok.app/Skok');obj=lief.parse(buf)
 assert lief.MachO.check_layout(obj)[0]
 wide='ARM64' in ipa;w=8 if wide else 4
 vm=u.Uc(u.UC_ARCH_ARM64 if wide else u.UC_ARCH_ARM,0)
 pc,sp,lr,r=(b.UC_ARM64_REG_PC,b.UC_ARM64_REG_SP,b.UC_ARM64_REG_LR,b.UC_ARM64_REG_X0) if wide else (a.UC_ARM_REG_PC,a.UC_ARM_REG_SP,a.UC_ARM_REG_LR,a.UC_ARM_REG_R0)
 vm.mem_map(0x100000,0x50000);vm.mem_write(0x100000,buf);vm.reg_write(sp,0x14f000)
 for i,x in enumerate(obj.bindings):vm.mem_write(0x108000+i*w,(0x120000+4*i).to_bytes(w,'little'))
 VOLATILE=[getattr(b,'UC_ARM64_REG_X%d'%n) for n in range(1,19)] if wide else [a.UC_ARM_REG_R1,a.UC_ARM_REG_R2,a.UC_ARM_REG_R3,a.UC_ARM_REG_R9,a.UC_ARM_REG_R12]
 methods={};calls=[];straznik=[False];STRET=None if wide else 7;DLSYM=7 if wide else 8
 def read(p):return bytes(vm.mem_read(p,120)).split(b'\0')[0].decode()
 def hook(vm,addr,size,data):
  i=(addr-0x120000)//4
  arg=[vm.reg_read(r+n) for n in range(4)]
  if i==4:methods[read(arg[1])]=arg[2]
  if i==2:calls.append(read(arg[1]))
  yes=i==2 and (calls[-1] in ('respondsToSelector:','isKindOfClass:','writeToURL:atomically:encoding:error:') or straznik[0] and calls[-1]=='isEqualToString:')
  if i==STRET:vm.mem_write(arg[0],struct.pack('ffff',0,0,320,480))
  if i==DLSYM:calls.append('dlsym:'+read(arg[1]));vm.reg_write(r,0);vm.reg_write(pc,vm.reg_read(lr));return
  if i==6:vm.emu_stop();return
  no=i==2 and calls[-1]=='isEqualToString:' and not yes
  # Jak prawdziwe biblioteki Apple: wywołanie może zniszczyć rejestry ulotne (r9 na armv7, x9-x18 na arm64)
  for reg in VOLATILE:vm.reg_write(reg,0xdead0000)
  vm.reg_write(r,arg[0] if i==1 else 1 if yes else 0 if no else 0x130000);vm.reg_write(pc,vm.reg_read(lr))
 vm.hook_add(u.UC_HOOK_CODE,hook,begin=0x120000,end=0x120040)
 vm.emu_start(0x104000,0x140000,count=10000)
 vm.reg_write(lr,0x140000);vm.emu_start(methods['application:didFinishLaunchingWithOptions:'],0x140000,count=10000)
 assert calls[-1]=='loadFileURL:allowingReadAccessToURL:'
 assert calls.count('addScriptMessageHandler:name:')==2 and calls.count('addUserScript:')==2,calls
 for need in ['setCategory:withOptions:error:','setMediaTypesRequiringUserActionForPlayback:','addScriptMessageHandler:name:','stringWithContentsOfURL:encoding:error:','addUserScript:','setAutoresizingMask:']:assert need in calls,need
 launch=len(calls)
 vm.reg_write(lr,0x140000);vm.emu_start(methods['userContentController:didReceiveScriptMessage:'],0x140000,count=10000)
 assert calls[launch:][-1]=='writeToURL:atomically:encoding:error:',calls[launch:]
 print(ipa,'start:',len(calls[:launch]),'wywolan, zapis postepu:',calls[launch:])
 # Straznik: zdarzenia trafiaja do osobnego pliku, potem powiadomienie i zegar sprawdzania nagrod
 straznik[0]=True;mark=len(calls)
 vm.reg_write(lr,0x140000);vm.emu_start(methods['userContentController:didReceiveScriptMessage:'],0x140000,count=10000)
 got=calls[mark:]
 assert got.index('writeToURL:atomically:encoding:error:')<got.index('dlsym:notify_post')<got.index('scheduledTimerWithTimeInterval:target:selector:userInfo:repeats:'),got
 assert 'straznik-zdarzenia.json' not in got
 mark=len(calls)
 vm.reg_write(lr,0x140000);vm.emu_start(methods['straznikTick:'],0x140000,count=10000)
 assert 'stringWithContentsOfURL:encoding:error:' in calls[mark:],calls[mark:]
 print(ipa,'Straznik:',got)

# Signed packages: every DEB and the .tipa carry a valid ad hoc signature of the right kind,
# sit at the path their jailbreak type expects and declare the matching architecture.
import subprocess,tempfile,hashlib,plistlib,gzip,json,sign
from pathlib import Path
V=Path('VERSION').read_text().strip()
layout={'Legacy-ARMv7':('iphoneos-arm','Applications',False,'9.0'),'Modern-rootful':('iphoneos-arm','Applications',True,'11.0'),
 'Modern-rootless':('iphoneos-arm64','var/jb/Applications',True,'11.0'),'Modern-roothide':('iphoneos-arm64e','Applications',True,'11.0')}
for label,(arch,root,wide,minos) in layout.items():
 deb='Skok-%s-%s.deb'%(V,label)
 field=lambda k:subprocess.run(['dpkg-deb','-f',deb,k],capture_output=True,text=True,check=True).stdout.strip()
 assert field('Architecture')==arch and field('Version')==V+'~beta1',deb
 with tempfile.TemporaryDirectory() as t:
  subprocess.run(['dpkg-deb','-x',deb,t],check=True)
  app=Path(t,root,'Skok.app');exe=(app/'Skok').read_bytes();info=(app/'Info.plist').read_bytes()
  assert sign.layout(exe)[0]==wide and plistlib.loads(info)['MinimumOSVersion']==minos
  assert (app/'Skok').stat().st_mode&0o111
  assert lief.MachO.check_layout(lief.parse(exe))[0]
  print(deb,arch,'/'+root,'CDHash',sign.check(exe,info))
with zipfile.ZipFile('Skok-%s-TrollStore.tipa'%V) as f:
 print('TrollStore.tipa CDHash',sign.check(f.read('Payload/Skok.app/Skok'),f.read('Payload/Skok.app/Info.plist')))

# Repo for Cydia/Sileo/Zebra and the app source for KSign/ESign/AltStore
site=Path('site')
if site.exists():
 packages=(site/'Packages').read_bytes();assert gzip.decompress((site/'Packages.gz').read_bytes())==packages
 release=(site/'Release').read_text()
 assert hashlib.sha256(packages).hexdigest() in release
 for stanza in packages.decode().strip().split('\n\n'):
  s=dict(l.split(': ',1) for l in stanza.splitlines())
  data=(site/s['Filename']).read_bytes()
  assert len(data)==int(s['Size']) and hashlib.sha256(data).hexdigest()==s['SHA256'],s['Filename']
  assert (site/'depictions'/(s['Package']+'.json')).exists()
 source=json.loads((site/'apps.json').read_text())
 for app in source['apps']:
  for v in app['versions']:
   ipa=site/v['downloadURL'].split('/',3)[3].split('/',1)[1]
   assert ipa.stat().st_size==v['size']==app['size']
   with zipfile.ZipFile(ipa) as f:info=plistlib.loads(f.read('Payload/Skok.app/Info.plist'))
   assert (info['CFBundleIdentifier'],info['CFBundleShortVersionString'],info['CFBundleVersion'],info['MinimumOSVersion'])==(app['bundleIdentifier'],v['version'],v['buildVersion'],v['minOSVersion'])
 print('Repo:',len(packages.decode().strip().split('\n\n')),'paczek, zrodlo aplikacji:',len(source['apps']))
