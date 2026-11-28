# thing to test
calc = False
try:
    import qr_draw
    import qr_mat
    import encoding as qr_encode
except ImportError:
    import QR_DRAW as qr_draw
    import QR_MAT as qr_mat
    import ENCODING as qr_encode
    calc = True

def print_ascii(grid, quiet = 4):
    size = len(grid)
    for _ in range(quiet):
        print(" " * (size + 2 * quiet))
    for r in range(size):
        row = " " * quiet
        for c in range(size):
            row += "██" if grid[r][c] else "  "
        row += " " * quiet
        print(row)
    for _ in range(quiet):
        print(" " * (size + 2 * quiet))

def run_test(text, version = 1, data_cap = 19, ecc_cap = 7, ecc_bits_2 = 0b01, utm = False):
    codewords, final_text = qr_encode.build_codewords(text, version, data_cap, ecc_cap, ad=utm)
    grid, mask = qr_mat.select(version, codewords, ecc_bits_2=ecc_bits_2)
    '''
    print("input:", text)
    print("encoded as:", final_text)
    print("codewords:", len(codewords), codewords)
    print("mask:", mask)
    print_ascii(grid)
    print(grid)
    '''
    t = qr_draw.draw_qr(grid, use_turtle=not calc)
    return t
run_test("67")
input()