try:
    from GF256 import *
except ImportError as e:
    from gf256 import * #calculator stuff
#padding bytes
_pad = (0xEC, 0x11)



BLOCK_TABLE = {
    0b01: {  # L
        1:(1,19,19,7), 2:(1,34,34,10), 3:(1,55,55,15),
        4:(1,80,80,20), 5:(1,108,108,26), 6:(2,68,68,18),
        7:(2,78,78,20), 8:(2,97,97,24), 9:(2,116,116,30),
        10:(4,68,69,18), 11:(4,81,81,20), 12:(4,92,93,24),
        13:(4,107,107,26), 14:(4,115,116,30), 15:(6,87,88,22),
        16:(6,98,99,24), 17:(6,107,108,28), 18:(6,120,121,30),
        19:(7,113,114,28), 20:(8,107,108,28), 21:(8,116,117,28),
        22:(9,111,112,28), 23:(9,121,122,30), 24:(10,117,118,30),
        25:(12,106,107,26), 26:(12,114,115,28), 27:(12,122,123,30),
        28:(13,117,118,30), 29:(14,116,117,30), 30:(15,115,116,30),
        31:(16,115,116,30), 32:(17,115,115,30), 33:(18,115,116,30),
        34:(19,115,116,30), 35:(19,121,122,30), 36:(20,121,122,30),
        37:(21,122,123,30), 38:(22,122,123,30), 39:(24,117,118,30),
        40:(25,118,119,30)
    },
    0b00: {  # M
        1:(1,16,16,10), 2:(1,28,28,16), 3:(1,44,44,26),
        4:(2,32,32,18), 5:(2,43,43,24), 6:(4,27,27,16),
        7:(4,31,31,18), 8:(4,38,39,22), 9:(5,36,37,22),
        10:(5,43,44,26), 11:(5,50,51,30), 12:(8,36,37,22),
        13:(9,37,38,22), 14:(9,40,41,24), 15:(10,41,42,24),
        16:(10,45,46,28), 17:(11,46,47,28), 18:(13,43,44,26),
        19:(14,44,45,26), 20:(16,41,42,26), 21:(17,42,42,26),
        22:(17,46,46,28), 23:(18,47,48,28), 24:(20,45,46,28),
        25:(21,47,48,28), 26:(23,46,47,28), 27:(25,45,46,28),
        28:(26,45,46,28), 29:(28,45,46,28), 30:(29,47,48,28),
        31:(31,46,47,28), 32:(33,46,47,28), 33:(35,46,47,28),
        34:(37,46,47,28), 35:(38,47,48,28), 36:(40,47,48,28),
        37:(43,46,47,28), 38:(45,46,47,28), 39:(47,47,48,28),
        40:(49,47,48,28)
    },
    0b11: {  # Q
        1:(1,13,13,13), 2:(1,22,22,22), 3:(2,17,17,18),
        4:(2,24,24,26), 5:(4,15,16,18), 6:(4,19,19,24),
        7:(6,14,15,18), 8:(6,18,19,22), 9:(8,16,17,20),
        10:(8,19,20,24), 11:(8,22,23,28), 12:(10,20,21,26),
        13:(12,20,21,24), 14:(16,16,17,20), 15:(12,24,25,30),
        16:(17,19,20,24), 17:(16,22,23,28), 18:(18,22,23,28),
        19:(21,21,22,26), 20:(20,24,25,30), 21:(23,22,23,28),
        22:(23,24,25,30), 23:(25,24,25,30), 24:(27,24,25,30),
        25:(29,24,25,30), 26:(34,22,23,28), 27:(34,23,24,30),
        28:(35,24,25,30), 29:(38,23,24,30), 30:(40,24,25,30),
        31:(43,24,25,30), 32:(45,24,25,30), 33:(48,24,25,30),
        34:(51,24,25,30), 35:(53,24,25,30), 36:(56,24,25,30),
        37:(59,24,25,30), 38:(62,24,25,30), 39:(65,24,25,30),
        40:(68,24,25,30)
    },
    0b10: {  # H
        1:(1,9,9,17), 2:(1,16,16,28), 3:(2,13,13,22),
        4:(4,9,9,16), 5:(4,11,12,22), 6:(4,15,15,28),
        7:(5,13,14,26), 8:(6,14,15,26), 9:(8,12,13,24),
        10:(8,15,16,28), 11:(11,12,13,24), 12:(11,14,15,28),
        13:(16,11,12,22), 14:(16,12,13,24), 15:(18,12,13,24),
        16:(16,15,16,30), 17:(19,14,15,28), 18:(21,14,15,28),
        19:(25,13,14,26), 20:(25,15,16,28), 21:(25,16,17,30),
        22:(34,13,13,24), 23:(30,15,16,30), 24:(32,16,17,30),
        25:(35,15,16,30), 26:(37,16,17,30), 27:(40,15,16,30),
        28:(42,15,16,30), 29:(45,15,16,30), 30:(48,15,16,30),
        31:(51,15,16,30), 32:(54,15,16,30), 33:(57,15,16,30),
        34:(60,16,17,30), 35:(63,15,16,30), 36:(66,15,16,30),
        37:(70,15,16,30), 38:(74,15,16,30), 39:(77,15,16,30),
        40:(81,15,16,30)
    }
}


def advertise(text): 
    #let everyone know you are so cool and scanned a qr code that came from a calculator
    lower = text.lower()
    if not (lower.startswith("https://") or lower.startswith("http://")):
        #not a link, return
        return text
    sep = "&" if "?" in text else "?"
    return text + sep + "utm_source=calculator&utm_medium=qr&utm_campaign=QRx"#repo name as campaign name
def push_bits(data, value, width):
    for i in range(width-1, -1, -1):
        data.append((value >> i) & 1)
def bits_to_bytes(bits):
    #convert a list of bits to a list of bytes
    for i in range(0, len(bits), 8):
        byte = 0
        for j in bits[i:i+8]:
            byte = (byte << 1) | j
        yield byte
def char_count_bits(version):
    #return the number of bits used to encode the character count for a given version
    if 1 <= version <= 9:
        return 8
    else:
        return 16

def encode_data(text, version, data_cap, ad=True):
    payload = advertise(text) if ad else text
    raw = payload.encode("utf-8")

    width = char_count_bits(version)
    max_len = (1 << width) - 1
    if len(raw) > max_len:
        raise ValueError("Data too long for version %d: %d bytes, max %d bytes" % (version, len(raw), max_len))

    max_bits = data_cap * 8
    bits = []

    push_bits(bits, 0b0100, 4)  # Byte mode indicator
    push_bits(bits, len(raw), width)  # Character count indicator

    for byte in raw:
        push_bits(bits, byte, 8)  # Data bytes
    terminator_len = min(4, max_bits - len(bits))
    if terminator_len > 0:
        bits.extend([0] * terminator_len)  # Terminator

    while len(bits) % 8 != 0 and len(bits) < max_bits:
        bits.append(0)  # Pad to byte boundary
    codewords = list(bits_to_bytes(bits))
    if len(codewords) > data_cap:
        raise ValueError("Data too long for version %d: %d bytes, max %d bytes" % (version, len(codewords), data_cap))
    pad_idx = 0
    while len(codewords) < data_cap:
        codewords.append(_pad[pad_idx & 1])  # Pad bytes
        pad_idx += 1
    return codewords, payload

def interleave(data_codewords, version, ecc_bits_2):
    nb, short, long, ecc_len = BLOCK_TABLE[ecc_bits_2][version]

    num_long = len(data_codewords) - nb * short
    num_short = nb - num_long

    data_blocks = []
    ecc_blocks = []
    idx = 0

    for block_len in [short] * num_short + [long] * num_long:
        blk = data_codewords[idx:idx + block_len]
        idx += block_len

        data_blocks.append(blk)
        ecc_blocks.append(rs_encode(blk, ecc_len))

    out = []
    for i in range(long):
        for blk in data_blocks:
            if i < len(blk):
                out.append(blk[i])

    for i in range(ecc_len):
        for ecc in ecc_blocks:
            out.append(ecc[i])

    return out



def build_codewords(text, version, data_cap, ecc_cap, ecc_bits_2, ad=False):
    codewords, payload = encode_data(text, version, data_cap, ad)
    return interleave(codewords, version, ecc_bits_2), payload