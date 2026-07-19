import re
from flask import Flask, render_template, request

app = Flask(__name__)

# DES tables
PC1 = [57, 49, 41, 33, 25, 17, 9,
       1, 58, 50, 42, 34, 26, 18,
       10, 2, 59, 51, 43, 35, 27,
       19, 11, 3, 60, 52, 44, 36,
       63, 55, 47, 39, 31, 23, 15,
       7, 62, 54, 46, 38, 30, 22,
       14, 6, 61, 53, 45, 37, 29,
       21, 13, 5, 28, 20, 12, 4]
PC2 = [14, 17, 11, 24, 1, 5,
       3, 28, 15, 6, 21, 10,
       23, 19, 12, 4, 26, 8,
       16, 7, 27, 20, 13, 2,
       41, 52, 31, 37, 47, 55,
       30, 40, 51, 45, 33, 48,
       44, 49, 39, 56, 34, 53,
       46, 42, 50, 36, 29, 32]
IP = [58, 50, 42, 34, 26, 18, 10, 2,
      60, 52, 44, 36, 28, 20, 12, 4,
      62, 54, 46, 38, 30, 22, 14, 6,
      64, 56, 48, 40, 32, 24, 16, 8,
      57, 49, 41, 33, 25, 17, 9, 1,
      59, 51, 43, 35, 27, 19, 11, 3,
      61, 53, 45, 37, 29, 21, 13, 5,
      63, 55, 47, 39, 31, 23, 15, 7]
FP = [40, 8, 48, 16, 56, 24, 64, 32,
      39, 7, 47, 15, 55, 23, 63, 31,
      38, 6, 46, 14, 54, 22, 62, 30,
      37, 5, 45, 13, 53, 21, 61, 29,
      36, 4, 44, 12, 52, 20, 60, 28,
      35, 3, 43, 11, 51, 19, 59, 27,
      34, 2, 42, 10, 50, 18, 58, 26,
      33, 1, 41, 9, 49, 17, 57, 25]
E = [32, 1, 2, 3, 4, 5,
     4, 5, 6, 7, 8, 9,
     8, 9, 10, 11, 12, 13,
     12, 13, 14, 15, 16, 17,
     16, 17, 18, 19, 20, 21,
     20, 21, 22, 23, 24, 25,
     24, 25, 26, 27, 28, 29,
     28, 29, 30, 31, 32, 1]
P = [16, 7, 20, 21,
     29, 12, 28, 17,
     1, 15, 23, 26,
     5, 18, 31, 10,
     2, 8, 24, 14,
     32, 27, 3, 9,
     19, 13, 30, 6,
     22, 11, 4, 25]
SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]
SBOXES = [
    [[14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
     [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
     [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
     [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]],
    [[15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
     [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
     [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
     [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9]],
    [[10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
     [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
     [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
     [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12]],
    [[7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
     [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
     [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
     [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14]],
    [[2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
     [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
     [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
     [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3]],
    [[12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
     [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
     [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
     [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13]],
    [[4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
     [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
     [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
     [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12]],
    [[13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
     [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
     [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
     [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11]]
]

# S-DES tables
P10 = [3, 5, 2, 7, 4, 10, 1, 9, 8, 6]
P8 = [6, 3, 7, 4, 8, 5, 10, 9]
IP_SDES = [2, 6, 3, 1, 4, 8, 5, 7]
IP_INV_SDES = [4, 1, 3, 5, 7, 2, 8, 6]
EP = [4, 1, 2, 3, 2, 3, 4, 1]
P4 = [2, 4, 3, 1]
S0 = [[1, 0, 3, 2], [3, 2, 1, 0], [0, 2, 1, 3], [3, 1, 3, 2]]
S1 = [[0, 1, 2, 3], [2, 0, 1, 3], [3, 0, 1, 0], [2, 1, 0, 3]]

# AES tables
SBOX_AES = [
    0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5,
    0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76,
    0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0,
    0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0,
    0xb7, 0xfd, 0x93, 0x26, 0x36, 0x3f, 0xf7, 0xcc,
    0x34, 0xa5, 0xe5, 0xf1, 0x71, 0xd8, 0x31, 0x15,
    0x04, 0xc7, 0x23, 0xc3, 0x18, 0x96, 0x05, 0x9a,
    0x07, 0x12, 0x80, 0xe2, 0xeb, 0x27, 0xb2, 0x75,
    0x09, 0x83, 0x2c, 0x1a, 0x1b, 0x6e, 0x5a, 0xa0,
    0x52, 0x3b, 0xd6, 0xb3, 0x29, 0xe3, 0x2f, 0x84,
    0x53, 0xd1, 0x00, 0xed, 0x20, 0xfc, 0xb1, 0x5b,
    0x6a, 0xcb, 0xbe, 0x39, 0x4a, 0x4c, 0x58, 0xcf,
    0xd0, 0xef, 0xaa, 0xfb, 0x43, 0x4d, 0x33, 0x85,
    0x45, 0xf9, 0x02, 0x7f, 0x50, 0x3c, 0x9f, 0xa8,
    0x51, 0xa3, 0x40, 0x8f, 0x92, 0x9d, 0x38, 0xf5,
    0xbc, 0xb6, 0xda, 0x21, 0x10, 0xff, 0xf3, 0xd2,
    0xcd, 0x0c, 0x13, 0xec, 0x5f, 0x97, 0x44, 0x17,
    0xc4, 0xa7, 0x7e, 0x3d, 0x64, 0x5d, 0x19, 0x73,
    0x60, 0x81, 0x4f, 0xdc, 0x22, 0x2a, 0x90, 0x88,
    0x46, 0xee, 0xb8, 0x14, 0xde, 0x5e, 0x0b, 0xdb,
    0xe0, 0x32, 0x3a, 0x0a, 0x49, 0x06, 0x24, 0x5c,
    0xc2, 0xd3, 0xac, 0x62, 0x91, 0x95, 0xe4, 0x79,
    0xe7, 0xc8, 0x37, 0x6d, 0x8d, 0xd5, 0x4e, 0xa9,
    0x6c, 0x56, 0xf4, 0xea, 0x65, 0x7a, 0xae, 0x08,
    0xba, 0x78, 0x25, 0x2e, 0x1c, 0xa6, 0xb4, 0xc6,
    0xe8, 0xdd, 0x74, 0x1f, 0x4b, 0xbd, 0x8b, 0x8a,
    0x70, 0x3e, 0xb5, 0x66, 0x48, 0x03, 0xf6, 0x0e,
    0x61, 0x35, 0x57, 0xb9, 0x86, 0xc1, 0x1d, 0x9e,
    0xe1, 0xf8, 0x98, 0x11, 0x69, 0xd9, 0x8e, 0x94,
    0x9b, 0x1e, 0x87, 0xe9, 0xce, 0x55, 0x28, 0xdf,
    0x8c, 0xa1, 0x89, 0x0d, 0xbf, 0xe6, 0x42, 0x68,
    0x41, 0x99, 0x2d, 0x0f, 0xb0, 0x54, 0xbb, 0x16
]
INV_SBOX_AES = [SBOX_AES.index(i) for i in range(256)]
RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]

# S-AES tables
SBOX_SAES = {0x0: 0x9, 0x1: 0x4, 0x2: 0xA, 0x3: 0xB,
              0x4: 0xD, 0x5: 0x1, 0x6: 0x8, 0x7: 0x5,
              0x8: 0x6, 0x9: 0x2, 0xA: 0x0, 0xB: 0x3,
              0xC: 0xC, 0xD: 0xE, 0xE: 0xF, 0xF: 0x7}
INV_SBOX_SAES = {v: k for k, v in SBOX_SAES.items()}


def permute(bits, table):
    return ''.join(bits[i - 1] for i in table)


def left_rotate(bits, count):
    return bits[count:] + bits[:count]


def xor_bits(a, b):
    return ''.join('1' if x != y else '0' for x, y in zip(a, b))


def normalize_string(value):
    return re.sub(r'[^0-9A-Fa-f]', '', value)


def parse_bits(value, expected_length, allow_hex=False):
    if not value:
        raise ValueError('Input kosong')
    raw = normalize_string(value)
    if allow_hex and re.fullmatch(r'[0-9A-Fa-f]+', raw):
        if len(raw) * 4 != expected_length:
            raise ValueError(f'Panjang hex harus {expected_length // 4} digit')
        return bin(int(raw, 16))[2:].zfill(expected_length)
    if re.fullmatch(r'[01]+', raw):
        if len(raw) != expected_length:
            raise ValueError(f'Panjang biner harus {expected_length} bit')
        return raw
    raise ValueError('Format input tidak valid')


def format_hex(bits):
    return format(int(bits, 2), f'0{len(bits) // 4}X')


def nibble_to_hex(bits):
    return format(int(bits, 2), 'X')


def hex_to_bytes(hex_string):
    return bytes.fromhex(normalize_string(hex_string))


def bytes_to_matrix(state):
    return [[state[row + 4 * col] for col in range(4)] for row in range(4)]


def matrix_to_state(matrix):
    state = [0] * 16
    for row in range(4):
        for col in range(4):
            state[row + 4 * col] = matrix[row][col]
    return state


def pmul(a, b):
    res = 0
    for i in range(8):
        if b & 1:
            res ^= a
        high = a & 0x80
        a = (a << 1) & 0xFF
        if high:
            a ^= 0x1B
        b >>= 1
    return res & 0xFF


def aes_sub_bytes(state):
    return [SBOX_AES[b] for b in state]


def aes_inv_sub_bytes(state):
    return [INV_SBOX_AES[b] for b in state]


def aes_shift_rows(state):
    matrix = bytes_to_matrix(state)
    for r in range(4):
        matrix[r] = matrix[r][r:] + matrix[r][:r]
    return matrix_to_state(matrix)


def aes_inv_shift_rows(state):
    matrix = bytes_to_matrix(state)
    for r in range(4):
        matrix[r] = matrix[r][-r:] + matrix[r][:-r]
    return matrix_to_state(matrix)


def aes_mix_columns(state):
    matrix = bytes_to_matrix(state)
    for col in range(4):
        a = [matrix[row][col] for row in range(4)]
        matrix[0][col] = pmul(a[0], 2) ^ pmul(a[1], 3) ^ a[2] ^ a[3]
        matrix[1][col] = a[0] ^ pmul(a[1], 2) ^ pmul(a[2], 3) ^ a[3]
        matrix[2][col] = a[0] ^ a[1] ^ pmul(a[2], 2) ^ pmul(a[3], 3)
        matrix[3][col] = pmul(a[0], 3) ^ a[1] ^ a[2] ^ pmul(a[3], 2)
    return matrix_to_state(matrix)


def aes_inv_mix_columns(state):
    matrix = bytes_to_matrix(state)
    for col in range(4):
        a = [matrix[row][col] for row in range(4)]
        matrix[0][col] = pmul(a[0], 0x0E) ^ pmul(a[1], 0x0B) ^ pmul(a[2], 0x0D) ^ pmul(a[3], 0x09)
        matrix[1][col] = pmul(a[0], 0x09) ^ pmul(a[1], 0x0E) ^ pmul(a[2], 0x0B) ^ pmul(a[3], 0x0D)
        matrix[2][col] = pmul(a[0], 0x0D) ^ pmul(a[1], 0x09) ^ pmul(a[2], 0x0E) ^ pmul(a[3], 0x0B)
        matrix[3][col] = pmul(a[0], 0x0B) ^ pmul(a[1], 0x0D) ^ pmul(a[2], 0x09) ^ pmul(a[3], 0x0E)
    return matrix_to_state(matrix)


def aes_add_round_key(state, round_key):
    return [s ^ k for s, k in zip(state, round_key)]


def aes_rot_word(word):
    return word[1:] + word[:1]


def aes_sub_word(word):
    return [SBOX_AES[b] for b in word]


def aes_xor_word(a, b):
    return [x ^ y for x, y in zip(a, b)]


def aes_key_schedule(key_bytes):
    words = [list(key_bytes[i:i + 4]) for i in range(0, 16, 4)]
    for i in range(4, 44):
        temp = words[i - 1].copy()
        if i % 4 == 0:
            temp = aes_sub_word(aes_rot_word(temp))
            temp[0] ^= RCON[i // 4 - 1]
        words.append(aes_xor_word(words[i - 4], temp))
    round_keys = [sum(words[4 * i:4 * i + 4], []) for i in range(11)]
    return round_keys


def aes_key_schedule_log(key_bytes):
    words = [list(key_bytes[i:i + 4]) for i in range(0, 16, 4)]
    expansion = []
    for i in range(4, 44):
        prev = words[i - 1].copy()
        xor_input = words[i - 4].copy()
        step = {
            'word_index': i,
            'input_word': [format(value, '02X') for value in prev],
            'xor_input': [format(value, '02X') for value in xor_input]
        }
        temp = prev.copy()
        if i % 4 == 0:
            rot = aes_rot_word(temp)
            sub = aes_sub_word(rot)
            rcon = RCON[i // 4 - 1]
            temp = sub.copy()
            temp[0] ^= rcon
            step.update({
                'rot_word': [format(value, '02X') for value in rot],
                'sub_word': [format(value, '02X') for value in sub],
                'rcon': format(rcon, '02X'),
                'after_rcon': [format(value, '02X') for value in temp]
            })
        word = aes_xor_word(xor_input, temp)
        step['word'] = [format(value, '02X') for value in word]
        expansion.append(step)
        words.append(word)
    round_keys = [sum(words[4 * j:4 * j + 4], []) for j in range(11)]
    schedule = []
    for round_index, round_key in enumerate(round_keys):
        detail = {
            'round': round_index,
            'rows': aes_state_hex(round_key),
            'key': [format(value, '02X') for value in round_key]
        }
        if round_index > 0:
            detail['key_step'] = expansion[(round_index - 1) * 4]
        else:
            detail['key_step'] = None
        schedule.append(detail)
    return round_keys, schedule


def aes_state_hex(state):
    matrix = bytes_to_matrix(state)
    return [' '.join(format(value, '02X') for value in row) for row in matrix]


def des_sbox(bits6, table):
    row = int(bits6[0] + bits6[-1], 2)
    col = int(bits6[1:5], 2)
    return format(table[row][col], '04b')


def sdes_sbox(bits4, table):
    row = int(bits4[0] + bits4[-1], 2)
    col = int(bits4[1:3], 2)
    return format(table[row][col], '02b')


def generate_des_keys(key_bits):
    log = []
    permuted = permute(key_bits, PC1)
    left, right = permuted[:28], permuted[28:]
    keys = []
    log.append({'step': 'PC-1', 'value': permuted})
    for round_index, shift in enumerate(SHIFTS, start=1):
        left = left_rotate(left, shift)
        right = left_rotate(right, shift)
        combined = left + right
        round_key = permute(combined, PC2)
        keys.append(round_key)
        log.append({'round': round_index, 'C': left, 'D': right, 'PC2': round_key})
    return keys, log


def des_process(input_bits, key_bits, mode='encrypt'):
    errors = []
    keys, key_log = generate_des_keys(key_bits)
    subkeys = keys if mode == 'encrypt' else list(reversed(keys))
    ip_result = permute(input_bits, IP)
    left, right = ip_result[:32], ip_result[32:]
    rounds = []
    for idx, round_key in enumerate(subkeys, start=1):
        expanded = permute(right, E)
        xored = xor_bits(expanded, round_key)
        soutput = ''
        sboxes = []
        for box_index in range(8):
            block = xored[6 * box_index:6 * box_index + 6]
            output = des_sbox(block, SBOXES[box_index])
            sboxes.append({'box': box_index + 1, 'input': block, 'output': output})
            soutput += output
        p_result = permute(soutput, P)
        new_right = xor_bits(left, p_result)
        round_data = {
            'round': idx,
            'L': left,
            'R': right,
            'E': expanded,
            'XOR': xored,
            'S': sboxes,
            'P': p_result,
            'newR': new_right
        }
        if idx < 16:
            left, right = right, new_right
            round_data['swapped'] = True
        else:
            left, right = new_right, right
            round_data['swapped'] = False
        round_data['afterL'] = left
        round_data['afterR'] = right
        rounds.append(round_data)
    preoutput = left + right
    fp_result = permute(preoutput, FP)
    return {
        'input': input_bits,
        'key': key_bits,
        'key_schedule': key_log,
        'ip': ip_result,
        'rounds': rounds,
        'preoutput': preoutput,
        'output': fp_result,
        'cipher_hex': format_hex(fp_result)
    }


def generate_sdes_keys(key_bits):
    p10 = permute(key_bits, P10)
    left, right = p10[:5], p10[5:]
    ls1_left = left_rotate(left, 1)
    ls1_right = left_rotate(right, 1)
    k1 = permute(ls1_left + ls1_right, P8)
    ls2_left = left_rotate(ls1_left, 2)
    ls2_right = left_rotate(ls1_right, 2)
    k2 = permute(ls2_left + ls2_right, P8)
    return [
        {
            'step': 'P10',
            'value': p10,
            'left': left,
            'right': right
        },
        {
            'round': 1,
            'left_before': left,
            'right_before': right,
            'left_after': ls1_left,
            'right_after': ls1_right,
            'LS1': ls1_left + ls1_right,
            'K1': k1
        },
        {
            'round': 2,
            'left_before': ls1_left,
            'right_before': ls1_right,
            'left_after': ls2_left,
            'right_after': ls2_right,
            'LS2': ls2_left + ls2_right,
            'K2': k2
        }
    ], k1, k2


def sdes_fk(left, right, key):
    expanded = permute(right, EP)
    xor_result = xor_bits(expanded, key)
    left_half = xor_result[:4]
    right_half = xor_result[4:8]
    s0_input = left_half[0] + left_half[-1] + left_half[1:3]
    s1_input = right_half[0] + right_half[-1] + right_half[1:3]
    s0_row = int(s0_input[0] + s0_input[-1], 2)
    s0_col = int(s0_input[1:3], 2)
    s1_row = int(s1_input[0] + s1_input[-1], 2)
    s1_col = int(s1_input[1:3], 2)
    r0 = sdes_sbox(s0_input, S0)
    r1 = sdes_sbox(s1_input, S1)
    merged = r0 + r1
    p4 = permute(merged, P4)
    result = xor_bits(left, p4)
    return {
        'expanded': expanded,
        'xor': xor_result,
        'left_half': left_half,
        'right_half': right_half,
        'S0': {
            'in': s0_input,
            'row': s0_row,
            'col': s0_col,
            'out': r0
        },
        'S1': {
            'in': s1_input,
            'row': s1_row,
            'col': s1_col,
            'out': r1
        },
        'merged': merged,
        'P4': p4,
        'output': result
    }


def sdes_process(input_bits, key_bits, mode='encrypt'):
    key_log, k1, k2 = generate_sdes_keys(key_bits)
    if mode == 'encrypt':
        round_keys = [k1, k2]
    else:
        round_keys = [k2, k1]
    ip = permute(input_bits, IP_SDES)
    left, right = ip[:4], ip[4:]
    rounds = []
    for idx, key in enumerate(round_keys, start=1):
        fk = sdes_fk(left, right, key)
        new_left = fk['output']
        const_left = left
        const_right = right
        if idx == 1:
            left, right = right, new_left
        else:
            left, right = new_left, right
        rounds.append({
            'round': idx,
            'key': key,
            'fk': fk,
            'L': const_left,
            'R': const_right,
            'newL': left,
            'newR': right,
            'swapped': idx == 1
        })
    preoutput = left + right
    result = permute(preoutput, IP_INV_SDES)
    return {
        'input': input_bits,
        'key': key_bits,
        'mode': mode,
        'ip': ip,
        'key_schedule': key_log,
        'rounds': rounds,
        'preoutput': preoutput,
        'output': result
    }


def aes_state_flat(state):
    return ' '.join(format(value, '02X') for value in state)


def aes_state_to_hex_table(state):
    return [format(value, '02X') for value in state]


def aes_process(input_hex, key_hex, mode='encrypt'):
    state = list(hex_to_bytes(input_hex))
    key = list(hex_to_bytes(key_hex))
    round_keys, key_schedule = aes_key_schedule_log(key)
    logs = {
        'input_state': aes_state_hex(state),
        'key_schedule': [aes_state_hex(k) for k in round_keys],
        'key_schedule_detail': key_schedule,
        'rounds': []
    }

    if mode == 'encrypt':
        state = aes_add_round_key(state, round_keys[0])
        logs['after_initial_addroundkey'] = aes_state_hex(state)
        logs['initial_roundkey'] = aes_state_hex(round_keys[0])
        for round_index in range(1, 10):
            subbytes = aes_sub_bytes(state)
            shiftrows = aes_shift_rows(subbytes)
            mixcolumns = aes_mix_columns(shiftrows)
            state = aes_add_round_key(mixcolumns, round_keys[round_index])
            logs['rounds'].append({
                'round': round_index,
                'subbytes': aes_state_hex(subbytes),
                'shiftrows': aes_state_hex(shiftrows),
                'mixcolumns': aes_state_hex(mixcolumns),
                'addroundkey': aes_state_hex(state),
                'roundkey': aes_state_hex(round_keys[round_index]),
                'result': aes_state_hex(state)
            })
        subbytes = aes_sub_bytes(state)
        shiftrows = aes_shift_rows(subbytes)
        state = aes_add_round_key(shiftrows, round_keys[10])
        logs['final_round'] = {
            'subbytes': aes_state_hex(subbytes),
            'shiftrows': aes_state_hex(shiftrows),
            'roundkey': aes_state_hex(round_keys[10]),
            'result': aes_state_hex(state)
        }
        logs['final'] = aes_state_hex(state)
    else:
        state = aes_add_round_key(state, round_keys[10])
        logs['after_initial_addroundkey'] = aes_state_hex(state)
        logs['initial_roundkey'] = aes_state_hex(round_keys[10])
        for round_index in reversed(range(1, 10)):
            inv_shiftrows = aes_inv_shift_rows(state)
            inv_subbytes = aes_inv_sub_bytes(inv_shiftrows)
            addroundkey = aes_add_round_key(inv_subbytes, round_keys[round_index])
            inv_mixcolumns = aes_inv_mix_columns(addroundkey)
            logs['rounds'].append({
                'round': round_index,
                'inv_shiftrows': aes_state_hex(inv_shiftrows),
                'inv_subbytes': aes_state_hex(inv_subbytes),
                'addroundkey': aes_state_hex(addroundkey),
                'inv_mixcolumns': aes_state_hex(inv_mixcolumns),
                'roundkey': aes_state_hex(round_keys[round_index]),
                'result': aes_state_hex(inv_mixcolumns)
            })
            state = inv_mixcolumns
        logs['rounds'].reverse()
        final_shiftrows = aes_inv_shift_rows(state)
        final_subbytes = aes_inv_sub_bytes(final_shiftrows)
        state = aes_add_round_key(final_subbytes, round_keys[0])
        logs['final_round'] = {
            'inv_shiftrows': aes_state_hex(final_shiftrows),
            'inv_subbytes': aes_state_hex(final_subbytes),
            'roundkey': aes_state_hex(round_keys[0]),
            'result': aes_state_hex(state)
        }
        logs['final'] = aes_state_hex(state)

    return {
        'input': input_hex.upper(),
        'key': key_hex.upper(),
        'output': ''.join(format(value, '02X') for value in state),
        'logs': logs
    }


def saes_rot_nib(byte):
    return ((byte << 4) & 0xF0) | ((byte >> 4) & 0x0F)


def saes_sub_nib(byte):
    return (SBOX_SAES[(byte >> 4) & 0xF] << 4) | SBOX_SAES[byte & 0xF]


def saes_inv_sub_nib(byte):
    return (INV_SBOX_SAES[(byte >> 4) & 0xF] << 4) | INV_SBOX_SAES[byte & 0xF]


def saes_mul4(value):
    return saes_mul(value, 4)


def saes_mix_columns(state):
    s0, s1, s2, s3 = state
    return [s0 ^ saes_mul4(s2), s1 ^ saes_mul4(s3), saes_mul4(s0) ^ s2, saes_mul4(s1) ^ s3]


def saes_mul(value, factor):
    result = 0
    for i in range(4):
        if factor & 1:
            result ^= value
        factor >>= 1
        carry = value & 0x8
        value = (value << 1) & 0xF
        if carry:
            value ^= 0x3
    return result


def saes_inv_mix_columns(state):
    s0, s1, s2, s3 = state
    return [saes_mul(s0, 0x9) ^ saes_mul(s2, 0x2),
            saes_mul(s1, 0x9) ^ saes_mul(s3, 0x2),
            saes_mul(s0, 0x2) ^ saes_mul(s2, 0x9),
            saes_mul(s1, 0x2) ^ saes_mul(s3, 0x9)]


def saes_key_schedule(key_bits):
    k0 = int(key_bits[:8], 2)
    k1 = int(key_bits[8:], 2)
    w0, w1 = k0, k1
    g1 = saes_rot_nib(w1)
    sub1 = saes_sub_nib(g1)
    w2 = w0 ^ sub1 ^ 0x80
    w3 = w2 ^ w1
    g3 = saes_rot_nib(w3)
    sub3 = saes_sub_nib(g3)
    w4 = w2 ^ sub3 ^ 0x30
    w5 = w4 ^ w3

    def to_bin(value):
        return format(value, '08b')

    def to_hex(value):
        return format(value, '02X')

    key_info = {
        'w0': to_bin(w0),
        'w1': to_bin(w1),
        'w2': to_bin(w2),
        'w3': to_bin(w3),
        'w4': to_bin(w4),
        'w5': to_bin(w5),
        'K0': to_hex(k0) + to_hex(k1),
        'K1': to_hex(w2) + to_hex(w3),
        'K2': to_hex(w4) + to_hex(w5),
        'steps': [
            {
                'word': 'w0',
                'previous': None,
                'rot': None,
                'sub': None,
                'rcon': None,
                'xor_prev': None,
                'value': to_bin(w0)
            },
            {
                'word': 'w1',
                'previous': None,
                'rot': None,
                'sub': None,
                'rcon': None,
                'xor_prev': None,
                'value': to_bin(w1)
            },
            {
                'word': 'w2',
                'previous': to_bin(w1),
                'rot': to_bin(g1),
                'sub': to_bin(sub1),
                'rcon': '10000000',
                'xor_prev': to_bin(w0),
                'value': to_bin(w2)
            },
            {
                'word': 'w3',
                'previous': to_bin(w2),
                'rot': None,
                'sub': None,
                'rcon': None,
                'xor_prev': to_bin(w1),
                'value': to_bin(w3)
            },
            {
                'word': 'w4',
                'previous': to_bin(w3),
                'rot': to_bin(g3),
                'sub': to_bin(sub3),
                'rcon': '00110000',
                'xor_prev': to_bin(w2),
                'value': to_bin(w4)
            },
            {
                'word': 'w5',
                'previous': to_bin(w4),
                'rot': None,
                'sub': None,
                'rcon': None,
                'xor_prev': to_bin(w3),
                'value': to_bin(w5)
            }
        ]
    }
    # Add visual 2x2 nibble state for each word and round key (K0,K1,K2)
    def word_state_bytes(val):
        hi = (val >> 4) & 0xF
        lo = val & 0xF
        # represent as two rows (duplicate row for 2x2 alignment)
        row = f"{format(hi,'X')} {format(lo,'X')}"
        return [row, row]

    def key_state_from_words(a, b):
        # a and b are 8-bit words; produce 2x2 matrix as strings
        a_hi = (a >> 4) & 0xF
        a_lo = a & 0xF
        b_hi = (b >> 4) & 0xF
        b_lo = b & 0xF
        return [f"{format(a_hi,'X')} {format(a_lo,'X')}", f"{format(b_hi,'X')} {format(b_lo,'X')}"]

    key_info['w0_state'] = word_state_bytes(w0)
    key_info['w1_state'] = word_state_bytes(w1)
    key_info['w2_state'] = word_state_bytes(w2)
    key_info['w3_state'] = word_state_bytes(w3)
    key_info['w4_state'] = word_state_bytes(w4)
    key_info['w5_state'] = word_state_bytes(w5)
    key_info['K0_state'] = key_state_from_words(k0, k1)
    key_info['K1_state'] = key_state_from_words(w2, w3)
    key_info['K2_state'] = key_state_from_words(w4, w5)
    # attach state entries into steps for easier template rendering
    for step in key_info['steps']:
        name = step.get('word')
        state_key = f"{name}_state"
        step['state'] = key_info.get(state_key)

    return key_info


def saes_process(input_bits, key_bits, mode='encrypt'):
    key_info = saes_key_schedule(key_bits)
    state = [int(input_bits[i:i + 4], 2) for i in range(0, 16, 4)]
    k0 = [int(key_bits[i:i + 4], 2) for i in range(0, 16, 4)]
    k1 = [int(format(int(key_info['K1'], 16), '016b')[i:i + 4], 2) for i in range(0, 16, 4)]
    k2 = [int(format(int(key_info['K2'], 16), '016b')[i:i + 4], 2) for i in range(0, 16, 4)]
    log = {'keys': key_info, 'rounds': []}

    def format_state(bits):
        return ' '.join(format(n, 'X') for n in bits)

    def format_matrix(bits):
        return [' '.join(format(n, 'X') for n in bits[0:2]), ' '.join(format(n, 'X') for n in bits[2:4])]

    def shift_rows(vals):
        return [vals[0], vals[1], vals[3], vals[2]]

    log['initial_state'] = format_matrix(state)
    # prefer the key_info matrix representations (K?_state) for UAS key-expansion display
    log['k0_state'] = key_info.get('K0_state')
    log['k1_state'] = key_info.get('K1_state')
    log['k2_state'] = key_info.get('K2_state')

    if mode == 'encrypt':
        state0 = [a ^ b for a, b in zip(state, k0)]
        log['addround0'] = format_state(state0)
        log['state_after_addround0'] = format_matrix(state0)
        state1 = [SBOX_SAES[n] for n in state0]
        log['subnib1'] = format_state(state1)
        log['subnib1_state'] = format_matrix(state1)
        state2 = shift_rows(state1)
        log['shiftrows1'] = format_state(state2)
        log['shiftrows1_state'] = format_matrix(state2)
        state3 = saes_mix_columns(state2)
        log['mixcolumns1'] = format_state(state3)
        log['mixcolumns1_state'] = format_matrix(state3)
        state4 = [a ^ b for a, b in zip(state3, k1)]
        log['addround1'] = format_state(state4)
        log['state_after_addround1'] = format_matrix(state4)
        state5 = [SBOX_SAES[n] for n in state4]
        log['subnib2'] = format_state(state5)
        log['subnib2_state'] = format_matrix(state5)
        state6 = shift_rows(state5)
        log['shiftrows2'] = format_state(state6)
        log['shiftrows2_state'] = format_matrix(state6)
        state7 = [a ^ b for a, b in zip(state6, k2)]
        log['addround2'] = format_state(state7)
        log['state_after_addround2'] = format_matrix(state7)
        log['final_state'] = format_matrix(state7)
        return {
            'input': input_bits,
            'key': key_bits,
            'output': ''.join(format(n, 'b').zfill(4) for n in state7),
            'log': log
        }
    else:
        state0 = [a ^ b for a, b in zip(state, k2)]
        log['addround2'] = format_state(state0)
        log['state_after_addround2'] = format_matrix(state0)
        state1 = shift_rows(state0)
        log['shiftrows2'] = format_state(state1)
        log['shiftrows2_state'] = format_matrix(state1)
        state2 = [INV_SBOX_SAES[n] for n in state1]
        log['inv_subnib2'] = format_state(state2)
        log['inv_subnib2_state'] = format_matrix(state2)
        state3 = [a ^ b for a, b in zip(state2, k1)]
        log['addround1'] = format_state(state3)
        log['state_after_addround1'] = format_matrix(state3)
        state4 = saes_inv_mix_columns(state3)
        log['inv_mixcolumns1'] = format_state(state4)
        log['inv_mixcolumns1_state'] = format_matrix(state4)
        state5 = shift_rows(state4)
        log['inv_shiftrows1'] = format_state(state5)
        log['inv_shiftrows1_state'] = format_matrix(state5)
        state6 = [INV_SBOX_SAES[n] for n in state5]
        log['inv_subnib1'] = format_state(state6)
        log['inv_subnib1_state'] = format_matrix(state6)
        state7 = [a ^ b for a, b in zip(state6, k0)]
        log['addround0'] = format_state(state7)
        log['state_after_addround0'] = format_matrix(state7)
        log['final_state'] = format_matrix(state7)
        return {
            'input': input_bits,
            'key': key_bits,
            'output': ''.join(format(n, 'b').zfill(4) for n in state7),
            'log': log
        }


def handle_des(form):
    plain = form.get('data', '')
    key = form.get('key', '')
    mode = form.get('mode', 'encrypt')
    fmt = form.get('format', 'hex')
    try:
        bits = parse_bits(plain, 64, allow_hex=(fmt == 'hex'))
        key_bits = parse_bits(key, 64, allow_hex=(fmt == 'hex'))
    except ValueError as exc:
        return {'error': str(exc), 'form': form}
    result = des_process(bits, key_bits, mode)
    result['mode'] = mode
    result['format'] = fmt
    result['hex_input'] = format_hex(bits)
    result['hex_key'] = format_hex(key_bits)
    result['form'] = form
    return result


def handle_sdes(form):
    data = form.get('data', '')
    key = form.get('key', '')
    mode = form.get('mode', 'encrypt')
    try:
        bits = parse_bits(data, 8, allow_hex=False)
        key_bits = parse_bits(key, 10, allow_hex=False)
    except ValueError as exc:
        return {'error': str(exc), 'form': form}
    result = sdes_process(bits, key_bits, mode)
    result['mode'] = mode
    result['output_hex'] = format_hex(result['output'])
    result['form'] = form
    return result


def handle_aes(form):
    data = form.get('data', '')
    key = form.get('key', '')
    mode = form.get('mode', 'encrypt')
    try:
        bits = normalize_string(data)
        key_bits = normalize_string(key)
        if len(bits) != 32 or len(key_bits) != 32:
            raise ValueError('Plaintext dan key AES harus 32 digit hex (128-bit)')
        bytes.fromhex(bits)
        bytes.fromhex(key_bits)
    except ValueError as exc:
        return {'error': str(exc), 'form': form}
    result = aes_process(bits, key_bits, mode)
    result['mode'] = mode
    result['output_binary'] = bin(int(result['output'], 16))[2:].zfill(128)
    result['form'] = form
    return result


def handle_saes(form):
    data = form.get('data', '')
    key = form.get('key', '')
    mode = form.get('mode', 'encrypt')
    format_choice = form.get('format', 'bin')
    try:
        if format_choice == 'hex':
            bits = parse_bits(data, 16, allow_hex=True)
            key_bits = parse_bits(key, 16, allow_hex=True)
        else:
            bits = parse_bits(data, 16, allow_hex=False)
            key_bits = parse_bits(key, 16, allow_hex=False)
    except ValueError as exc:
        return {'error': str(exc), 'form': form}
    result = saes_process(bits, key_bits, mode)
    result['mode'] = mode
    result['format'] = format_choice
    result['output_hex'] = format_hex(result['output'])
    result['form'] = form
    return result


def module_defaults():
    return {'des': None, 'sdes': None, 'aes': None, 'saes': None}


@app.route('/', methods=['GET', 'POST'])
def index():
    results = module_defaults()
    active = 'landing'
    if request.method == 'POST':
        module = request.form.get('module')
        active = module
        if module == 'des':
            results['des'] = handle_des(request.form)
        elif module == 'sdes':
            results['sdes'] = handle_sdes(request.form)
        elif module == 'aes':
            results['aes'] = handle_aes(request.form)
        elif module == 'saes':
            results['saes'] = handle_saes(request.form)
    return render_template('index.html', results=results, active=active)


if __name__ == '__main__':
    app.run(debug=True)
