# Make the Computer Draw a Box
Pragyan Nanda | 2501010238 | K = 38

## Run
Requires Python 3 and the official Nand2Tetris desktop software (https://www.nand2tetris.org/software).

1. Run `python assembler.py Box.asm` in this folder. This generates Box.hack.
2. Run `python verify.py` for independent local instruction-level tests.
3. Copy CPU.hdl, Memory.hdl and Computer.hdl into the official projects/05 folder (back up existing files). Copy your working lab chips into the same folder if desired; otherwise the simulator uses built-in dependencies. This package uses built-in ALU, ARegister, DRegister, PC, RAM16K, Screen, Keyboard, ROM32K and elementary gates by default.
4. In Hardware Simulator, load and run CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst, ComputerRect.tst separately. Capture each successful result. Do not claim a pass until observed.
5. For Add.asm, Max.asm, Rect.asm and Pong.asm from the official projects/06 directory (including subfolders), run `python assembler.py PATH/NAME.asm -o NAME.mine.hack`. Assemble the same source using the official Assembler, then compare binary lines with the generated reference. On Windows PowerShell: `Compare-Object (Get-Content NAME.mine.hack) (Get-Content PATH/NAME.hack)`; no output means identical. Capture evidence.
6. Open CPU Emulator, load Box.hack, set animation to No animation, run, click keyboard input and hold a key. Capture the box before releasing the key. Release and verify the box disappears.
7. Upload capstone/ to your existing lab GitHub repository and submit the completed report on ZOSIMA.

## Design
CPU decodes A/C instructions, controls ALU and destination registers, and uses zr/ng for jumps. Memory maps RAM, screen and keyboard. Computer connects ROM, CPU and Memory. Hack uses separate instruction ROM and data RAM (Harvard-style), although it illustrates stored-program execution.

Assembler pass 1 resolves labels; pass 2 encodes instructions and allocates variables from RAM 16. Duplicate labels warn and retain the first address. Box uses three words per row and advances by 32 words; it polls KBD between redraws. To move it down one row change 17600 to 17632 and reassemble.

Official tests and screenshots are pending: the desktop simulator and official test assets were not available in the creation environment. Local tests are not a substitute for official tests.
