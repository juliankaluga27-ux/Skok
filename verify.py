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
 methods={};calls=[]
 def read(p):return bytes(vm.mem_read(p,120)).split(b'\0')[0].decode()
 def hook(vm,addr,size,data):
  i=(addr-0x120000)//4
  arg=[vm.reg_read(r+n) for n in range(4)]
  if i==4:methods[read(arg[1])]=arg[2]
  if i==2:calls.append(read(arg[1]))
  if i==7:vm.mem_write(arg[0],struct.pack('ffff',0,0,320,480))
  if i==6:vm.emu_stop();return
  vm.reg_write(r,arg[0] if i==1 else 0x130000);vm.reg_write(pc,vm.reg_read(lr))
 vm.hook_add(u.UC_HOOK_CODE,hook,begin=0x120000,end=0x120020)
 vm.emu_start(0x104000,0x140000,count=10000)
 vm.reg_write(lr,0x140000);vm.emu_start(methods['application:didFinishLaunchingWithOptions:'],0x140000,count=10000)
 assert calls[-1]=='loadFileURL:allowingReadAccessToURL:'
 print(ipa,calls)
