DESTINATION_THRESHOLD = 20
PORT_THRESHOLD = 20
CONNECTION_THRESHOLD = 100
SCAN_RATE_THRESHOLD = 1.0


def detect_suspicious(row):
    try:
        is_dest_scan = (
            row["unique_destinations"] > DESTINATION_THRESHOLD
            and row["scan_rate"] > SCAN_RATE_THRESHOLD
        )

        is_port_scan = (
            row["unique_ports"] > PORT_THRESHOLD
            and row["scan_rate"] > SCAN_RATE_THRESHOLD
        )

        is_connection_burst = (
            row["connections"] > CONNECTION_THRESHOLD
            and row["scan_rate"] > SCAN_RATE_THRESHOLD
        )

        if is_dest_scan or is_port_scan or is_connection_burst:
            return "Backdoor/Analysis"

        return "Normal"

    except Exception:
        return "Unknown"