ENTRY(entry)
SECTIONS {
 . = 0x4000;
 .text : { *(.entry) *(.text*) *(.rodata*) }
 api = 0x8000;
 /DISCARD/ : { *(.ARM.exidx*) *(.eh_frame*) *(.comment*) *(.note*) }
}
