"""
Port Scanner
------------
Scans a target host for open ports within a specified range.
Uses Python's socket library — no third-party dependencies required.
"""

import socket
import ipaddress
from datetime import datetime


# Common ports and their typical services
COMMON_SERVICES = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
    443: "HTTPS", 445: "SMB", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 6379: "Redis", 8080: "HTTP-Alt", 8443: "HTTPS-Alt"
}


def resolve_host(host: str) -> str:
    """
    Resolve a hostname to an IP address.

    Args:
        host (str): Hostname or IP string.

    Returns:
        str: Resolved IP address.

    Raises:
        ValueError: If the host cannot be resolved.
    """
    try:
        ip = socket.gethostbyname(host)
        return ip
    except socket.gaierror:
        raise ValueError(f"Could not resolve host: {host}")


def scan_port(ip: str, port: int, timeout: float = 1.0) -> bool:
    """
    Check if a specific port is open on a given IP.

    Args:
        ip (str): Target IP address.
        port (int): Port number to scan.
        timeout (float): Connection timeout in seconds.

    Returns:
        bool: True if the port is open, False otherwise.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))
        sock.close()
        return result == 0
    except (socket.error, OSError):
        return False


def scan_range(ip: str, start_port: int, end_port: int) -> list:
    """
    Scan a range of ports on a given IP address.

    Args:
        ip (str): Target IP address.
        start_port (int): First port in the range.
        end_port (int): Last port in the range.

    Returns:
        list: List of open port numbers.
    """
    open_ports = []
    total = end_port - start_port + 1

    print(f"\n  Scanning {ip} from port {start_port} to {end_port}...")
    print(f"  Started at: {datetime.now().strftime('%H:%M:%S')}\n")

    for i, port in enumerate(range(start_port, end_port + 1)):
        # Progress indicator every 10%
        if total > 10 and i % max(1, total // 10) == 0:
            percent = int((i / total) * 100)
            print(f"  Progress: {percent}%", end='\r')

        if scan_port(ip, port):
            service = COMMON_SERVICES.get(port, "Unknown")
            open_ports.append((port, service))
            print(f"  [OPEN] Port {port:<6} — {service}")

    print(f"  Progress: 100%")
    return open_ports


def run():
    """Run the Port Scanner interactively."""
    print("\n" + "=" * 50)
    print("              PORT SCANNER")
    print("=" * 50)
    print("  WARNING: Only scan hosts you own or have")
    print("  explicit permission to scan.")
    print("=" * 50)

    while True:
        host = input("\nEnter target host/IP (or 'q' to quit): ").strip()

        if host.lower() == 'q':
            print("Returning to main menu...\n")
            break

        if not host:
            print("Please enter a valid host.")
            continue

        # Validate and resolve
        try:
            ip = resolve_host(host)
            if host != ip:
                print(f"  Resolved: {host} → {ip}")
        except ValueError as e:
            print(f"  Error: {e}")
            continue

        # Get port range
        try:
            start_input = input("Enter start port (default 1): ").strip()
            end_input = input("Enter end port (default 1024): ").strip()

            start_port = int(start_input) if start_input else 1
            end_port = int(end_input) if end_input else 1024

            if not (1 <= start_port <= 65535) or not (1 <= end_port <= 65535):
                print("  Ports must be between 1 and 65535.")
                continue

            if start_port > end_port:
                print("  Start port must be less than or equal to end port.")
                continue

            if (end_port - start_port) > 5000:
                confirm = input(f"  Scanning {end_port - start_port + 1} ports may take a while. Continue? (y/n): ")
                if confirm.lower() != 'y':
                    continue

        except ValueError:
            print("  Invalid port number. Please enter integers only.")
            continue

        # Run scan
        start_time = datetime.now()
        open_ports = scan_range(ip, start_port, end_port)
        elapsed = (datetime.now() - start_time).total_seconds()

        print(f"\n  {'=' * 40}")
        print(f"  Scan complete in {elapsed:.2f} seconds.")
        if open_ports:
            print(f"  {len(open_ports)} open port(s) found on {ip}:")
            for port, service in open_ports:
                print(f"    Port {port} — {service}")
        else:
            print(f"  No open ports found in range {start_port}–{end_port}.")
        print(f"  {'=' * 40}\n")
