from decoder.protocol_identifier import identify_protocol
from decoder.event_signatures import identify_event

def test_protocol():
    assert identify_protocol("0x3d9819210a31b4961b30ef54be2aed79b9c9cd3b") == "Compound Comptroller"
    assert identify_protocol("0x0000000000000000000000000000000000000000") == "Unknown"

def test_event():
    sig = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
    assert identify_event(sig).startswith("Transfer")