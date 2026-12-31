def signals(opcode):
    a = (opcode >> 5) & 1
    b = (opcode >> 4) & 1
    c = (opcode >> 6) & 1
    write = b or not a
    read = not (a or b)
    store = a and not b and not c
    immediate = not (a and (b or c))
    return tuple(map(int, (write, read, store, immediate, c)))


def decode_lw(word):
    opcode = word & 127
    funct3 = (word >> 12) & 7
    if not 0 <= word < 2**32 or opcode != 3 or funct3 != 2:
        raise ValueError('Expected LW')
    rd = (word >> 7) & 31
    rs1 = (word >> 15) & 31
    offset = word >> 20
    if offset >= 2048:
        offset -= 4096
    return f'LW x{rd}, {offset}(x{rs1})', signals(opcode)
