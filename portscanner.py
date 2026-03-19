import socket
import termcolor

targets = input("Enter the targets IP addresses or hostnames: ")
ports = int(input("Enter how many ports you want to scan: "))

def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)  # Set a timeout for the connection attempt
        result = sock.connect_ex((ip, port))
        if result == 0:
            print(f"Port {port} is open.")
        else:
            pass
        sock.close()
    except Exception as e:
        print(termcolor.color(f"Error scanning port {port} on {ip}: {e}", "red"))
        return False

def scan(ip, ports):
    print(termcolor.colored(f"Scanning {ip} for ports 1 to {ports}...", "green"))
    for port in range(1, ports + 1):
        scan_port(ip, port)

if "," in targets:
    print("Scanning multiple targets...")
    for ip in targets.split(","):
        scan(ip.strip(), ports)
else:
    print("Scanning single target...")
    scan(targets.strip(), ports)

