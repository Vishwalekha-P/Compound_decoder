# decoder/universal_decoder.py

from decoder.token_metadata import get_decimals


def decode_uint256_amount(hex_str: str, address: str) -> float:
    """
    Decode raw hex data into a human-readable token amount
    using the token's decimals.
    """
    if not hex_str or hex_str == "0x":
        return 0.0

    value = int(hex_str, 16)
    decimals = get_decimals(address)
    return value / (10 ** decimals)