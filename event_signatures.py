# decoder/event_signatures.py

EVENT_SIGNATURES = {
    # ERC20
    "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef": "Transfer(address,address,uint256)",
    "0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925": "Approval(address,address,uint256)",

    # Compound
    "0x13af4035d8ddffafc35f0b147a2f0d78c9c11b8f616f07c4b1c0ca23f0582ada": "Borrow(address,uint256,uint256,uint256)",
    "0x9c52a7f7f4b4e2f37db5e5c237affb0e9e9d0dbd15b70a1d2cfa4d3b9f6e8f9c": "RepayBorrow(address,address,uint256,uint256,uint256)",
    "0x7fcf442c4bfcf0a2f7d49be3e14c105a529d5900aa89e3d94e37ddca4f24d291": "Mint(address,uint256,uint256)",
    "0x0e3d1d2edb9b0d2fa034fa2d17c73f94a1b9a732fba9d6a693bc8896b6df7c1b": "Redeem(address,uint256,uint256)",
    "0xfc57d4dfb905d9c90efc2e43d2a4d2e8eb68d25907c5f93c3bb5c8ad0a4e0f24": "LiquidateBorrow(address,address,uint256,address,uint256)",
    "0xe5e2fb5f5a5a8a3a13f1c9a4e52a26eb1eaf0b0c7a6d9a11f8fa3ed1b6b6d42d": "AccrueInterest(uint256,uint256,uint256,uint256)",
}

def identify_event(topic0: str) -> str:
    if not topic0:
        return "UnknownEvent"
    return EVENT_SIGNATURES.get(topic0.lower(), "UnknownEvent")