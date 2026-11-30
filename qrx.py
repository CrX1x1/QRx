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

CAPACITY_L = [ #capacity for each version in low ecc
    None,  # version 0 doesn't exist
    (19, 7), (34, 10), (55, 15), (80, 20), (108, 26),
    (136, 36), (156, 40), (194, 48), (232, 60), (274, 72),
    (324, 80), (370, 96), (428, 104), (461, 120), (523, 132),
    (589, 144), (647, 168), (721, 180), (795, 196), (861, 224),
    (932, 224), (1006, 252), (1094, 270), (1174, 300), (1276, 312),
    (1370, 336), (1468, 360), (1531, 390), (1631, 420), (1735, 450),
    (1843, 480), (1955, 510), (2071, 540), (2191, 570), (2306, 570),
    (2434, 600), (2566, 630), (2702, 660), (2812, 720), (2956, 750),
] #from AI, i'm sure it's correct
CAPACITY_M = [ #capacity for each version in medium ecc
    None,
    (16, 10), (28, 16), (44, 26), (64, 36), (86, 48),
    (108, 64), (124, 72), (154, 88), (182, 110), (216, 130),
    (254, 150), (290, 176), (334, 198), (365, 216), (415, 240),
    (453, 280), (507, 308), (563, 338), (627, 364), (669, 416),
    (714, 442), (782, 476), (860, 504), (914, 560), (1000, 588),
    (1062, 644), (1128, 700), (1193, 728), (1267, 784), (1373, 812),
    (1455, 868), (1541, 924), (1631, 980), (1725, 1036), (1812, 1064),
    (1914, 1120), (1992, 1204), (2102, 1260), (2216, 1316), (2334, 1372),
]
CAPACITY_Q = [ #capacity for each version in quartile ecc
    None,
    (13, 13), (22, 22), (34, 36), (48, 52), (62, 72),
    (76, 96), (88, 108), (110, 132), (132, 160), (154, 192),
    (180, 224), (206, 260), (244, 288), (261, 320), (295, 360),
    (325, 408), (367, 448), (397, 504), (445, 546), (485, 600),
    (512, 644), (568, 690), (614, 750), (664, 810), (718, 870),
    (754, 952), (808, 1020), (871, 1050), (911, 1140), (985, 1200),
    (1033, 1290), (1115, 1350), (1171, 1440), (1231, 1530), (1286, 1590),
    (1354, 1680), (1426, 1770), (1502, 1860), (1582, 1950), (1666, 2040),
]
CAPACITY_H = [ #capacity for each version in high ecc
    None,
    (9, 17), (16, 28), (26, 44), (36, 64), (46, 88),
    (60, 112), (66, 130), (86, 156), (100, 192), (122, 224),
    (140, 264), (158, 308), (180, 352), (197, 384), (223, 432),
    (253, 480), (283, 532), (313, 588), (341, 650), (385, 700),
    (406, 750), (442, 816), (464, 900), (514, 960), (538, 1050),
    (596, 1110), (628, 1200), (661, 1260), (701, 1350), (745, 1440),
    (793, 1530), (845, 1620), (901, 1710), (961, 1800), (986, 1890),
    (1054, 1980), (1096, 2100), (1142, 2220), (1222, 2310), (1276, 2430),
]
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

def run(text, version = None, data_cap = 19, ecc_cap = 7, ecc_bits_2 = 0b01, utm = True):    
    # now to autopick a version if not passed
    text = qr_encode.advertise(text) if utm else text
    if ecc_bits_2 not in (0b00, 0b01, 0b10, 0b11):
        raise ValueError("Invalid ECC level")
    if version is not None and not (1 <= version <= 40):
        raise ValueError("Invalid version")
    cap = CAPACITY_L if ecc_bits_2 == 0b01 else CAPACITY_M if ecc_bits_2 == 0b00 else CAPACITY_Q if ecc_bits_2 == 0b11 else CAPACITY_H
    if version is None:
        raw_size = len(text.encode("utf-8"))
        for v in range(1, 41):
            data_cap, ecc_cap = cap[v]
            count_bits = 8 if v <= 9 else 16
            needed_bits = 4 + count_bits + raw_size * 8 + 4
            if needed_bits <= data_cap * 8:
                version = v
                break
        else:
            raise ValueError("Text too long for any version")
        data_cap, ecc_cap = cap[version]
    else:
        data_cap, ecc_cap = cap[version]
    '''
    print("version:", version, "data cap:", data_cap)
    print("text len:", len(text.encode("utf-8")))
    print(text)
    '''
    codewords, final_text = qr_encode.build_codewords(text, version, data_cap, ecc_cap, ecc_bits_2)
    grid, mask = qr_mat.select(version, codewords, ecc_bits_2=ecc_bits_2)

    '''
    print("input:", text)
    print("encoded as:", final_text)
    print("codewords:", len(codewords), codewords)
    print("mask:", mask)
    print_ascii(grid)
    print(grid)
    '''
    print(grid)
    t = qr_draw.draw_qr(grid, use_turtle=not calc)
    return t
    
'''
run("https://www.cemetech.net/users/CrX1x1")
input()
'''