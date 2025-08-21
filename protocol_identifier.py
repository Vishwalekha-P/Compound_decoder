# decoder/protocol_identifier.py

PROTOCOLS = {
    # Compound v2 addresses (Ethereum mainnet)
    "0x3d9819210a31b4961b30ef54be2aed79b9c9cd3b": "Compound Comptroller",
    "0x39aa39c021dfbae8fac545936693ac917d5e7563": "Compound cUSDC",
    "0x5d3a536e4d6dbd6114cc1ead35777bab948e3643": "Compound cDAI",
    "0x6c8c6b02e7b2be14d4fa6022dfd6d3d3f5f8602d": "Compound cETH",
    "0xf650c3d88d12db855b8bf7d11be6c55a4e07dcc9": "Compound cUSDT",
}

def identify_protocol(address: str) -> str:
    """Return protocol name if address is known, else 'Unknown'."""
    if not address:
        return "Unknown"
    return PROTOCOLS.get(address.lower(), "Unknown")