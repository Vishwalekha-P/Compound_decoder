# decoder/token_metadata.py

TOKEN_DECIMALS = {
    "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48": 6,   # USDC
    "0x6b175474e89094c44da98b954eedeac495271d0f": 18,  # DAI
    "0xdac17f958d2ee523a2206206994597c13d831ec7": 6,   # USDT
}

def get_decimals(address: str) -> int:
    """Return decimals for a known token, default 18 if not found."""
    if not address:
        return 18
    return TOKEN_DECIMALS.get(address.lower(), 18)