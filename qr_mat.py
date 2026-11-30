_format_poly = 0x537
_format_mask = 0x5412 #standard ISO mask pattern
_version_poly = 0x1f25

calc = False
if __import__("sys").implementation.name == "cpython":
    calc = False
else:
    calc = True
#calculator helpers
def bit_length(n):
    if n == 0:
        return 0
    length = 0
    while n:
        n >>= 1
        length += 1
    return length

def matrix_size(version):
    if version < 1 or version > 40:
        raise ValueError("Version must be between 1 and 40")
    return 17 + 4 * version

def alignment_coords(version):
    if version == 1:
        return []
    num = version // 7 + 2
    step = (version * 8 + num * 3 + 5) // (num * 4 - 4) * 2
    size = 17 + 4 * version
    coords = [6]
    pos = size - 7
    for _ in range(1, num):
        coords.append(pos)
        pos -= step
    return coords
def put_alignment(cells, reserved, version):
    coords = alignment_coords(version)
    for r in coords:
        for c in coords:
            #skip finder corners
            if (r < 9 and c < 9) or (r < 9 and c > len(cells) - 10) or (r > len(cells) - 10 and c < 9):
                continue
            #draw alignment patterns centered at (r, c)
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    on_edge = abs(dr) == 2 or abs(dc) == 2
                    center = dr == 0 and dc == 0
                    val = 1 if on_edge or center else 0
                    set_fixed(cells, reserved, r + dr, c + dc, val)
def make_matrix(size):
    cells = [[0] * size for _ in range(size)]
    reserved = [[False] * size for _ in range(size)]
    return cells, reserved

def set_fixed(cells, reserved, row, col, value):
    size = len(cells)
    if 0 <= row < size and 0 <= col < size:
        cells[row][col] = 1 if value else 0
        reserved[row][col] = True
def reserve_only(reserved, row, col):
    size = len(reserved)
    if 0 <= row < size and 0 <= col < size:
        reserved[row][col] = True
def put_finder(cells, reserved, t_row, l_col):
    # 7x7 finder pattern
    for dr in range(7):
        for dc in range(7):
            on_edge = dr in (0, 6) or dc in (0, 6)
            inner = 2 <= dr <= 4 and 2 <= dc <= 4
            val = 1 if on_edge or inner else 0
            set_fixed(cells, reserved, t_row + dr, l_col + dc, val)

    for d in range(-1, 8):
        for r, c in (
            (t_row - 1, l_col + d), 
            (t_row + 7, l_col + d), 
            (t_row + d, l_col - 1), 
            (t_row + d, l_col + 7)
        ):
            set_fixed(cells, reserved, r, c, 0)  # quiet zone
def put_timing(cells, reserved, version):
    size = len(cells)
    for idx in range(8, size - 8):
        bit = 1 if idx % 2 == 0 else 0
        if not reserved[6][idx]:
            set_fixed(cells, reserved, 6, idx, bit)
        if not reserved[idx][6]:
            set_fixed(cells, reserved, idx, 6, bit)

    set_fixed(cells, reserved, 4*version + 9, 8, 1)  # dark module

def reserve_format_info(reserved):
    size = len(reserved)
    for i in range(9):
        if i != 6:
            reserve_only(reserved, 8, i)  # top-left horizontal
            reserve_only(reserved, i, 8)  # top-left vertical
    #bottom-left vertical
    for i in range(7):
        reserve_only(reserved, size - 1 - i, 8)
    #top-right horizontal
    for i in range(8):
        reserve_only(reserved, 8, size - 8 + i)
def build_matrix(version):
    size = matrix_size(version)
    cells, reserved = make_matrix(size)

    # Place finder patterns
    put_finder(cells, reserved, 0, 0)  # top-left
    put_finder(cells, reserved, 0, size - 7)  # top-right
    put_finder(cells, reserved, size - 7, 0)  # bottom-left

    # Place timing patterns
    put_timing(cells, reserved, version)

    # Place alignment patterns
    put_alignment(cells, reserved, version)

    # Reserve format information areas
    reserve_format_info(reserved)

    #reserve version information areas if version >= 7
    reserve_version_info(reserved, version)

    return cells, reserved
def place_data(cells, reserved, codewords):
    size = len(cells)
    bits = []
    for byte in codewords:
        for shift in range(7, -1, -1):
            bits.append((byte >> shift) & 1)
    bit_idx = 0
    total_bits = len(bits)
    going_up = True
    col = size - 1
    while col > 0:
        if col == 6:  # Skip the vertical timing pattern
            col -= 1

        rows = range(size - 1, -1, -1) if going_up else range(size)
        for row in rows:
            for c in (col, col - 1):
                if not reserved[row][c]:
                    if bit_idx < total_bits:
                        cells[row][c] = bits[bit_idx]
                        bit_idx += 1
                    else:
                        cells[row][c] = 0  # pad with 0s if we run out of bits
                    #reserved[row][c] = True
        going_up = not going_up
        col -= 2
def mask(mask_id, r, c):
    if mask_id == 0:
        return (r + c) % 2 == 0
    elif mask_id == 1:
        return r % 2 == 0
    elif mask_id == 2:
        return c % 3 == 0
    elif mask_id == 3:
        return (r + c) % 3 == 0
    elif mask_id == 4:
        return (r // 2 + c // 3) % 2 == 0
    elif mask_id == 5:
        return (r * c) % 2 + (r * c) % 3 == 0
    elif mask_id == 6:
        return ((r * c) % 2 + (r * c) % 3) % 2 == 0
    elif mask_id == 7:
        return ((r + c) % 2 + (r * c) % 3) % 2 == 0
    else:
        raise ValueError("Invalid mask id")
def bch_format_bits(ecc_bits_2, mask_id):
    data5 = (ecc_bits_2 << 3) | (mask_id & 0b111)
    remainder = data5 << 10
    poly = _format_poly
    if not calc:
        deg_diff = remainder.bit_length() - poly.bit_length()
    else:
        deg_diff = bit_length(remainder) - bit_length(poly)
    while deg_diff >= 0:
        remainder ^= poly << deg_diff
        if not calc:
            deg_diff = remainder.bit_length() - poly.bit_length()
        else:
            deg_diff = bit_length(remainder) - bit_length(poly)
    raw_format_bits = (data5 << 10) | (remainder & 0x3FF)
    return (raw_format_bits ^ _format_mask) & 0x7FFF
def bch_version_bits(version):
    if version < 7:
        return 0
    rem = version
    for _ in range(12):
        rem = (rem << 1) ^ (_version_poly if (rem >> 11) & 1 else 0)
    return ((version << 12) | (rem & 0xFFF)) & 0x3FFFF
def reserve_version_info(reserved, version):
    if version < 7:
        return
    size = len(reserved)
    for c in range(6):
        for r in range(size - 11, size - 8):
            reserve_only(reserved, r, c)

    for r in range(6):
        for c in range(size - 11, size - 8):
            reserve_only(reserved, r, c)
'''
def stamp_version_info(cells, version):
    if version < 7:
        return
    size = len(cells)
    bits = bch_version_bits(version)
    idx = 0

    for c in range(6):
        for r in range(size - 11, size - 8):
            bit = (bits >> (17 - idx)) & 1
            cells[r][c] = bit
            idx += 1
    idx = 0
    for r in range(6):
        for c in range(size - 11, size - 8):
            bit = (bits >> (17 - idx)) & 1
            cells[r][c] = bit
            idx += 1
'''
def stamp_version_info(cells, version): #ai assisted
    if version < 7:
        return
    size = len(cells)
    bits = bch_version_bits(version)
    for i in range(18):
        bit = (bits >> i) & 1
        cells[size - 11 + (i % 3)][i // 3] = bit
        cells[i // 3][size - 11 + (i % 3)] = bit
'''
def stamp_format_info(cells, ecc_bits_2, mask_id):
    size = len(cells)
    format_bits = bch_format_bits(ecc_bits_2, mask_id)
    top_left_row = [0, 1, 2, 3, 4, 5, 7, 8, 8, 8, 8, 8, 8, 8, 8]
    top_left_col = [8, 8, 8, 8, 8, 8, 8, 8, 7, 5, 4, 3, 2, 1, 0]
    for i in range(15):
        bit = (format_bits >> (14 - i)) & 1
        cells[top_left_row[i]][top_left_col[i]] = bit
    for i in range(7):
        bit = (format_bits >> (14 - i)) & 1
        cells[size - 1 - i][8] = bit
    for i in range(8):
        bit = (format_bits >> (7 - i)) & 1
        cells[8][size - 8 + i] = bit
'''
def stamp_format_info(cells, ecc_bits_2, mask_id): #ai double fix lol
    size = len(cells)
    f = bch_format_bits(ecc_bits_2, mask_id)
    # copy 1: around the top-left finder
    for i in range(6):
        cells[i][8] = (f >> i) & 1
    cells[7][8] = (f >> 6) & 1
    cells[8][8] = (f >> 7) & 1
    cells[8][7] = (f >> 8) & 1
    for i in range(9, 15):
        cells[8][14 - i] = (f >> i) & 1
    # copy 2: bottom-left column and top-right row
    for i in range(8):
        cells[8][size - 1 - i] = (f >> i) & 1
    for i in range(8, 15):
        cells[size - 15 + i][8] = (f >> i) & 1

def penalty_score(cells):
    size = len(cells)
    score = 0
    # rule 1: consecutive modules in row/column in same color
    for r in range(size):
        count = 1
        for c in range(1, size):
            if cells[r][c] == cells[r][c - 1]:
                count += 1
            else:
                if count >= 5:
                    score += 3 + (count - 5)
                count = 1
        if count >= 5:
            score += 3 + (count - 5)
    for c in range(size):
        count = 1
        for r in range(1, size):
            if cells[r][c] == cells[r - 1][c]:
                count += 1
            else:
                if count >= 5:
                    score += 3 + (count - 5)
                count = 1
        if count >= 5:
            score += 3 + (count - 5)
    # rule 2: 2x2 blocks of same color
    for r in range(size - 1):
        for c in range(size - 1):
            if (cells[r][c] == cells[r][c + 1] == 
                cells[r + 1][c] == cells[r + 1][c + 1]):
                score += 3
    # rule 3: patterns similar to finder patterns
    pattern1 = [1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0]
    pattern2 = [0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1]
    for r in range(size):
        for c in range(size - 10):
            if cells[r][c:c + 11] == pattern1 or cells[r][c:c + 11] == pattern2:
                score += 40
    for c in range(size):
        for r in range(size - 10):
            if [cells[r + i][c] for i in range(11)] == pattern1 or [cells[r + i][c] for i in range(11)] == pattern2:
                score += 40
    # rule 4: balance of dark and light modules
    dark_count = sum(sum(row) for row in cells)
    total_count = size * size
    imbalance = abs(dark_count * 100 - total_count * 50)
    score += (imbalance // (total_count * 5)) * 10
    return score
def select(version, codewords, ecc_bits_2=0b01):
    base, reserved = build_matrix(version)
    place_data(base, reserved, codewords)
    size = len(base)

    best_grid = None
    best_mask = 0
    best_score = None

    for mask_id in range(8):
        candidate = [row[:] for row in base]
        for r in range(size):
            for c in range(size):
                if not reserved[r][c]:
                    if mask(mask_id, r, c):
                        candidate[r][c] ^= 1
        stamp_format_info(candidate, ecc_bits_2, mask_id)
        stamp_version_info(candidate, version)
        score = penalty_score(candidate)
        if best_score is None or score < best_score:
            best_score = score
            best_mask = mask_id
            best_grid = candidate
    return best_grid, best_mask