set -eu
python make.py
for a in armv7 aarch64; do
 opts=""
 # Apple ABI: r9 na armv7 jest ulotny (UIKit i objc_msgSend go nadpisują), a x18 na arm64 zarezerwowany przez system.
 # Kompilujemy na ogólny cel ELF, więc kompilator nie może trzymać w nich wartości przez wywołania.
 opts="-ffixed-x18"
 if [ "$a" = armv7 ]; then opts="-marm -mfloat-abi=soft -ffixed-r9"; fi
 python -m ziglang clang -target $a-none-elf $opts -Oz -fno-stack-protector -ffreestanding -fpie -fno-unwind-tables -c main.c -o $a.o
 python -m ziglang ld.lld -T link.ld --oformat=binary $a.o -o $a.bin
done
python pack.py
