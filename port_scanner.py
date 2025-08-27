import socket       # Allows Python talk to other computer via network protocols.
import threading    # Lets us run multiple tasks(port scans) at the same time. Without it, scanning would be slow.
import argparse     # Helps us accept input from the command line, like [--target google.com].

# Lock for printing without overlap
print_lock = threading.Lock()

# Scan a single port
def scan_port(ip, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:    # AF_NET means IPv4 address(like 192.168.1.1) and SOCK_STREAM means TCP protocol
        s.settimeout(1)  # Timeout of 1 second (if no response within 1 second, give up(so the program doesn't freeze)).
        try:
            s.connect((ip, port))   # We try to connect to the given (ip) on (port), if it is connect port is open else probably closed.
            with print_lock:
                print(f"[+] Port {port} is OPEN")   # If we connect sucessfully,we print the open port using (print_lock) so that two threads don't print at the same time.
        except:
            pass  # Port is closed or filtered (Ignore), If connection fails, we don't crash the program--we just skip it.

# Main scanning function
def scan_target(ip, start_port, end_port):
    print(f"\nScanning {ip} from port {start_port} to {end_port}...\n")

    threads = []
    for port in range(start_port, end_port + 1):
        thread = threading.Thread(target=scan_port, args=(ip, port))    # threading.Thread() creates the thread.
        threads.append(thread)
        thread.start()  # Begins running the thread immediately.

    for thread in threads:
        thread.join()   # means "Wait until all threads (port scans) are finished before going further." This makes sure the program doesn't print "Done!" before the scans are actually done.

    print("\n[+] Scan complete.")   # Simple message to show the scan is finished.

# CLI Argument Parser
def get_args():
    parser = argparse.ArgumentParser(description="Simple Python Port Scanner")  # [argparse] lets user to pass values via command line.
    parser.add_argument("--target", required=True, help="Target IP address or hostname")    # [--target]: required IP or domain
    parser.add_argument("--start", type=int, default=1, help="Start port (default: 1)")     # [--start]: start of port range (default is 1)
    parser.add_argument("--end", type=int, default=1024, help="End port (default: 1024)")   # [--end]: end of port range (default is 1024)
    return parser.parse_args()  # This (parser) what the user typed and sends it to the program.

# Entry point
if __name__ == "__main__":
    args = get_args()   # "Only run the following if this script is being run directly (not imported from somewhere else).", We then get the command-line arguments the user provided.
    try:
        target_ip = socket.gethostbyname(args.target)   # This converts a domain name into a IP address called DNS resolution.
        scan_target(target_ip, args.start, args.end)    # We now call the main function to scan the target!
    except socket.gaierror:     # If the domain name is wrong or doesn't exist, we catch the error and show a friendly message.
        print("[-] Invalid target. Please enter a valid IP address or domain.")


# Sockets for connecting to ports
# Thread for speed
# Argparse for user input