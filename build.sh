set -eu
python make.py
for a in armv7 aarch64; do
 opts=""
 if [ "$a" = armv7 ]; then opts="-marm -mfloat-abi=soft"; fi
 python -m ziglang clang -target $a-none-elf $opts -Oz -fno-stack-protector -ffreestanding -fpie -fno-unwind-tables -c main.c -o $a.o
 python -m ziglang ld.lld -T link.ld --oformat=binary $a.o -o $a.bin
done
python pack.py
