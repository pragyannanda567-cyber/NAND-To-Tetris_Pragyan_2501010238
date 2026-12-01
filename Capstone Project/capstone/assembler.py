"""Two-pass Hack assembler. Duplicate labels warn; first definition wins."""
import argparse
import re
from pathlib import Path

COMP = dict(zip('0 1 -1 D A !D !A -D -A D+1 A+1 D-1 A-1 D+A D-A A-D D&A D|A'.split(),
'0101010 0111111 0111010 0001100 0110000 0001101 0110001 0001111 0110011 0011111 0110111 0001110 0110010 0000010 0010011 0000111 0000000 0010101'.split()))
COMP.update({k.replace('A','M'): '1'+v[1:] for k,v in list(COMP.items()) if 'A' in k})
JUMP = {k:format(i,'03b') for i,k in enumerate(['','JGT','JEQ','JGE','JLT','JNE','JLE','JMP'])}
SYMBOL = re.compile(r'[A-Za-z_.$:][A-Za-z0-9_.$:]*\Z')

def assemble(source):
    symbols = {f'R{i}':i for i in range(16)}
    symbols.update(SP=0,LCL=1,ARG=2,THIS=3,THAT=4,SCREEN=16384,KBD=24576)
    labels = set()
    instructions = []
    for n, raw in enumerate(source.splitlines(),1):
        line = ''.join(raw.split('//',1)[0].split())
        if not line: continue
        if line.startswith('('):
            name = line[1:-1]
            if not line.endswith(')') or not SYMBOL.fullmatch(name): raise ValueError(f'Line {n}: invalid label')
            if name in labels:
                print(f'Warning: line {n}: duplicate label {name}; keeping first definition')
            elif name in symbols: raise ValueError(f'Line {n}: reserved label {name}')
            else:
                labels.add(name)
                symbols[name] = len(instructions)
        else: instructions.append((n,line))
    output = []
    next_var = 16
    for n,line in instructions:
        try:
            if line.startswith('@'):
                name = line[1:]
                if name.isascii() and name.isdigit(): value = int(name)
                else:
                    if not SYMBOL.fullmatch(name): raise ValueError('invalid symbol')
                    if name not in symbols:
                        if next_var >= 16384: raise ValueError('variable memory exhausted')
                        symbols[name] = next_var
                        next_var += 1
                    value = symbols[name]
                if not 0 <= value < 32768: raise ValueError('address out of range')
                output.append(format(value,'016b'))
            else:
                left, sep, jump = line.partition(';')
                dest, eq, comp = left.partition('=')
                if not eq: comp,dest = dest,''
                if any(c not in 'ADM' for c in dest) or len(set(dest)) != len(dest) or (eq and not dest) or (sep and not jump): raise ValueError('invalid destination or jump')
                output.append('111'+COMP[comp]+''.join('1' if c in dest else '0' for c in 'ADM')+JUMP[jump])
        except (ValueError,KeyError) as e: raise ValueError(f'Line {n}: invalid instruction {line}: {e}') from None
    return '\n'.join(output)+'\n' if output else ''

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('source',type=Path)
    parser.add_argument('-o','--output',type=Path)
    args = parser.parse_args()
    try:
        result = assemble(args.source.read_text())
        target = args.output or args.source.with_suffix('.hack')
        target.write_text(result)
        print(f'Created {target}')
    except (ValueError,OSError) as e: parser.exit(1,f'{e}\n')
