'''
import encoding as qr_encode
import qr_mat as qr_mat

codewords, payload = qr_encode.build_codewords("976", 1, 16, 10, 0b00, ad=False)
print(codewords)
grid, mask = qr_mat.select(1, codewords, ecc_bits_2=0b00)
print("mask:", mask)
print(grid[0])
print(grid[8])
print(grid[12])
'''
"""
Decode test for multi-block QR versions. Put next to encoding.py / qr_mat.py / gf256.py.
Needs (optional) opencv-python-headless >= 4.8 for auto-decode:  pip install opencv-python-headless
Without it, the script writes PNGs to ./test_out/ so you can scan them with your phone.

Expects build_codewords(text, version, data_cap, ecc_cap, ecc_bits_2, ad=False).
"""
"""
Compare qr_mat's grid against a known-good library, list vs list. No images.
Needs:  pip install qrcode
Expects build_codewords(text, version, data_cap, ecc_cap, ecc_bits_2, ad=False).
"""
'''
uncommented is made by ai lol
'''
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import encoding as qr_encode, qr_mat
except ImportError:
    import ENCODING as qr_encode, QR_MAT as qr_mat
import qrcode
from qrcode import constants

L, M, Q, H = 0b01, 0b00, 0b11, 0b10
REF_LEVEL = {L: constants.ERROR_CORRECT_L, M: constants.ERROR_CORRECT_M,
             Q: constants.ERROR_CORRECT_Q, H: constants.ERROR_CORRECT_H}
NAME = {L: "L", M: "M", Q: "Q", H: "H"}

# (version, ecc_bits_2, data_codewords, total_ecc_codewords)
CASES = [
    (1, M, 16, 10),     # single block (baseline)
    (3, Q, 34, 36),     # 2 blocks
    (5, Q, 62, 72),     # 4 blocks, unequal
    (6, L, 136, 36),    # 2 blocks
    (7, L, 156, 40),    # 2 blocks + version info
    (10, M, 216, 130),  # 5 blocks
]

# Slices to print when a case differs: (label, row_start, row_end, col_start, col_end); None = to edge
# Negative values count from the end, like Python slices.
SLICES = [
    ("format, top-left row 8",     8, 9, 0, 9),
    ("format, top-right row 8",    8, 9, -8, None),
    ("format, col 8 rows 0-8",     0, 9, 8, 9),
    ("format, col 8 bottom-left",  -7, None, 8, 9),
    ("version, bottom-left",       -11, -8, 0, 6),
    ("version, top-right",         0, 6, -11, -8),
]

def make_text(version, data_cap):
    n = data_cap - (2 if version <= 9 else 3) - 2
    base = "QRx interleave test 0123456789 "
    return (base * (n // len(base) + 1))[:n]

def region(r, c, n, v):
    if (r == 8 and (c < 9 or c >= n - 8)) or (c == 8 and (r < 9 or r >= n - 7)):
        return "format"
    if v >= 7 and ((n - 11 <= r < n - 8 and c < 6) or (r < 6 and n - 11 <= c < n - 8)):
        return "version"
    return "other"

def show(label, ours, ref, r0, r1, c0, c1):
    a = [row[c0:c1] for row in ours[r0:r1]]
    b = [row[c0:c1] for row in ref[r0:r1]]
    print("   %s%s" % (label, "" if a == b else "   <-- DIFFERS"))
    for ra, rb in zip(a, b):
        print("     ours:", "".join(map(str, ra)))
        print("     ref :", "".join(map(str, rb)))

total_fail = 0
for v, ecc, d, e in CASES:
    text = make_text(v, d)
    cw, _ = qr_encode.build_codewords(text, v, d, e, ecc, ad=False)
    ours, mask = qr_mat.select(v, cw, ecc_bits_2=ecc)

    qr = qrcode.QRCode(version=v, error_correction=REF_LEVEL[ecc], mask_pattern=mask, border=0)
    qr.add_data(text, optimize=0)      # optimize=0 -> plain byte mode, like encoding.py
    qr.make(fit=False)
    ref = [[1 if x else 0 for x in row] for row in qr.get_matrix()]

    n = len(ours)
    diffs = [(r, c) for r in range(n) for c in range(n) if ours[r][c] != ref[r][c]]
    counts = {}
    for r, c in diffs:
        k = region(r, c, n, v)
        counts[k] = counts.get(k, 0) + 1
    print("v%-2d %s mask %d  %s" % (v, NAME[ecc], mask,
          "IDENTICAL" if not diffs else "%d modules differ %s" % (len(diffs), counts)))
    if diffs:
        total_fail += 1
        print("   first diffs (row, col):", diffs[:20])
        for label, r0, r1, c0, c1 in SLICES:
            if "version" in label and v < 7:
                continue
            show(label, ours, ref, r0, r1, c0, c1)

print("\n%s" % ("all grids match the reference" if not total_fail else "%d case(s) differ" % total_fail))