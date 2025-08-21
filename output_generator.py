# decoder/output_generator.py
import json
from datetime import datetime

def save_decoded_logs(decoded_logs, output_file="decoded_output.json"):
    """
    Save decoded logs into a structured JSON file with a summary.
    """
    summary = {
        "totalLogsProcessed": len(decoded_logs),
        "protocolsIdentified": list({log["protocol"] for log in decoded_logs}),
        "eventTypeDistribution": {},
        "processingTimestamp": datetime.utcnow().isoformat() + "Z"
    }

    # Count events
    for log in decoded_logs:
        event = log["event"]
        summary["eventTypeDistribution"][event] = (
            summary["eventTypeDistribution"].get(event, 0) + 1
        )

    output = {
        "summary": summary,
        "decodedLogs": decoded_logs
    }

    with open(output_file, "w") as f:
        json.dump(output, f, indent=2)

    print(f"✅ Output saved to {output_file}")