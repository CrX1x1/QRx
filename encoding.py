try:
    from GF256 import *
except ImportError as e:
    from gf256 import * #calculator stuff
#padding bytes
_pad = (0xEC, 0x11)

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

def build_codewords(text, version, data_cap, ecc_cap, ad=True):
    codewords, payload = encode_data(text, version, data_cap, ad)
    ecc = rs_encode(codewords, ecc_cap)
    return codewords + ecc, payload