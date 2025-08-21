import json
from decoder.protocol_identifier import identify_protocol
from decoder.event_signatures import identify_event
from decoder.universal_decoder import decode_uint256_amount
from decoder.token_metadata import get_decimals

def decode_address(topic: str) -> str:
    """Extract Ethereum address from a topic field."""
    if not topic or topic == "0x":
        return None
    return "0x" + topic[-40:]  # last 20 bytes = address

# Load logs
with open("sample.json", "r") as f:
    data = json.load(f)

logs = data["logs"]

print("Total logs:", len(logs))

for i, log in enumerate(logs, 1):
    address = log["address"]
    protocol = identify_protocol(address)
    topic0 = log["topics"][0] if log["topics"] else None
    event = identify_event(topic0)

    # Default values
    from_addr = decode_address(log["topics"][1]) if len(log["topics"]) > 1 else None
    to_addr = decode_address(log["topics"][2]) if len(log["topics"]) > 2 else None
    raw_data = log["data"]

    # Decode amount using token decimals
    human_value = decode_uint256_amount(raw_data, address)

    print(f"\nLog {i}")
    print("Tx:", log["transactionHash"])
    print("Contract:", address)
    print("Protocol:", protocol)
    print("Event:", event)
    if from_addr and to_addr:
        print("From:", from_addr)
        print("To:", to_addr)
    print("Raw Data:", raw_data)
    print("Decoded Amount:", human_value)