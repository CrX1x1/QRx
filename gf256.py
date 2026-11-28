_primitive = 0x11d #whtever the hell this is

def gf_mul(a, b):
    #bitmask a and b
    a &= 0xff
    b &= 0xff
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & 0x100:
            a ^= _primitive
        b >>= 1
    return result & 0xff
def gf_inv(a):
    a &= 0xff
    if a == 0:
        raise ZeroDivisionError("Cannot compute inverse of zero in GF(256)")
    return gf_pow(a, 254)
def gf_div(a, b):
    a &= 0xff
    b &= 0xff
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero in GF(256)")
    return gf_mul(a, gf_inv(b))
def gf_pow(a, n):
    a &= 0xff
    if n < 0:
        a = gf_inv(a)
        n = -n
    result = 1
    while n:
        if n & 1:
            result = gf_mul(result, a)
        a = gf_mul(a, a)
        n >>= 1
    return result & 0xff
def poly_mul(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i in range(len(p)):
        for j in range(len(q)):
            result[i + j] ^= gf_mul(p[i], q[j])
    return result
def rs_gen(deg):
    if deg < 0:
        raise ValueError("Degree must be non-negative")
    g = [1]
    for i in range(deg):
        g = poly_mul(g, [1, gf_pow(2, i)])
    return g
def rs_encode(msg, deg):
    #return the reed-solomon parity bytes for msg
    if deg < 0:
        raise ValueError("Degree must be non-negative")
    if deg == 0:
        return []
    g = rs_gen(deg)
    #bitmask all in msg + [0]*deg
    e = [x & 0xff for x in msg] + [0] * deg
    for i in range(len(msg)):
        coef = e[i]
        if coef != 0:
            for j in range(len(g)):
                e[i + j] ^= gf_mul(coef, g[j])
    return e[len(msg):]
#autocomplete carried lmao