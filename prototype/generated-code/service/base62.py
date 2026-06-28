"""
Base62 encoding/decoding for URL short codes.
"""

BASE62_ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def encode(num: int) -> str:
    """Encode a number to Base62 string."""
    if num == 0:
        return BASE62_ALPHABET[0]
    
    base = len(BASE62_ALPHABET)
    arr = []
    while num:
        num, rem = divmod(num, base)
        arr.append(BASE62_ALPHABET[rem])
    
    arr.reverse()
    return ''.join(arr)


def decode(string: str) -> int:
    """Decode a Base62 string to number."""
    base = len(BASE62_ALPHABET)
    strlen = len(string)
    num = 0
    
    idx = 0
    for char in string:
        power = strlen - (idx + 1)
        num += BASE62_ALPHABET.index(char) * (base ** power)
        idx += 1
    
    return num
