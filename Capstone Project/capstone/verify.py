"""Independent instruction-level emulator for local Box tests; not an official HDL test."""
from pathlib import Path
from assembler import assemble

def run(rom, ram, steps, state=(0,0,0)):
    a,d,pc=state
    for _ in range(steps):
        ins=rom[pc]; pc+=1
        if ins<32768: a=ins; continue
        old=a; x=d; y=ram[a&32767] if ins&4096 else a
        if ins&2048: x=0
        if ins&1024: x=~x
        if ins&512: y=0
        if ins&256: y=~y
        v=(x+y) if ins&128 else (x&y)
        if ins&64: v=~v
        v &= 65535
        if ins&8: ram[old&32767]=v
        if ins&16: d=v
        if ins&32: a=v
        if ins & (2 if v==0 else 4 if v&32768 else 1): pc=old&32767
    return a,d,pc

if __name__=='__main__':
    base=Path(__file__).parent
    code=assemble((base/'Box.asm').read_text())
    assert code==(base/'Box.hack').read_text()
    assert assemble('@2\nD=A\n@3\nD=D+A\n@0\nM=D\n')=='0000000000000010\n1110110000010000\n0000000000000011\n1110000010010000\n0000000000000000\n1110001100001000\n'
    assert assemble('(X)\n@X\n(X)\n0;JMP\n').startswith('0000000000000000')
    rom=[int(x,2) for x in code.splitlines()]; ram=[0]*32768
    expected={16384+32*r+c for r in range(38,58) for c in range(3)}
    state=run(rom,ram,3000); assert not any(ram[16384:24576])
    ram[24576]=65; state=run(rom,ram,3000,state)
    assert {i for i in range(16384,24576) if ram[i]}==expected
    assert all(ram[i]==65535 for i in expected)
    print('PASS: key pressed, exactly 48 x 20 pixels at row 38')
    ram[24576]=0; run(rom,ram,3000,state); assert not any(ram[16384:24576])
    print('PASS: key released, screen clear')
