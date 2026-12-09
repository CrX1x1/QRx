# QRx

A QR code generator for the TI-84 Evo.

Generate scannable QR codes directly from the calculator. Supports QR version 1-40, the four error correction levels, automatic version selection, and an optional UTM tag to show everyone how cool you are.

## Features
 - Full QR Model 2 implementation (versions 1-40)
 - Error correction levels from L to H (L, M, Q, H)
 - automatic version selection based on payload length
 - Optional UTM campaign tagging for URLs
 - Native `ti_graphics` rendering (tried turtle, bad)
 - Works on both calculator and computer (well, for testing)

## Usage
### Calculator
1. Transfer the Python files to your calculator.
2. Run `main.py` (still in development)
3. Enter text / URL
4. Select ECC level and version (leave blank for auto)
5. Toggle UTM if you'd like
6. Press F1-F5 keys to generate.
7. Rerun program to generate again.

### Computer
1. Download the main_desktop.exe executable from Releases.
2. Input the necessary information as prompted.
3. Profit!

## Notes
 - Higher versions will cause the calculator to run out of memory. V1-V8 are known to work fine(and is enough in most cases)
 - The generator includes a UTM tag on links by default, it's toggleable
 - Quiet zone and scaling are done automatically.

## Eye Candy!
Cemetech Profile:
<br>
<img width="320" height="240" alt="cemetechQR" src="https://github.com/user-attachments/assets/3b8190e9-fa60-43d2-8329-a159c8478279" /> <br>
Funny number: <br>
<img width="320" height="240" alt="funnyNumber" src="https://github.com/user-attachments/assets/f92b10ca-3879-4466-91ab-0160433dde29" />
