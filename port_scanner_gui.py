import socket
import threading
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QTextEdit, QVBoxLayout, QHBoxLayout
)
from PyQt5.QtCore import Qt

class PortScanner(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Port Scanner")
        self.setGeometry(100, 100, 400, 400)
        self.init_ui()

    def init_ui(self):
        # Widgets
        self.label_target = QLabel("Target IP / Hostname:")
        self.input_target = QLineEdit()

        self.label_start_port = QLabel("Start Port:")
        self.input_start_port = QLineEdit()
        self.input_start_port.setPlaceholderText("Default: 1")

        self.label_end_port = QLabel("End Port:")
        self.input_end_port = QLineEdit()
        self.input_end_port.setPlaceholderText("Default: 1024")

        self.button_scan = QPushButton("Start Scan")
        self.button_scan.clicked.connect(self.start_scan)

        self.output = QTextEdit()
        self.output.setReadOnly(True)

        # Layouts
        layout = QVBoxLayout()

        layout.addWidget(self.label_target)
        layout.addWidget(self.input_target)

        layout.addWidget(self.label_start_port)
        layout.addWidget(self.input_start_port)

        layout.addWidget(self.label_end_port)
        layout.addWidget(self.input_end_port)

        layout.addWidget(self.button_scan)
        layout.addWidget(self.output)

        self.setLayout(layout)

    def start_scan(self):
        self.output.clear()

        target = self.input_target.text().strip()
        start_port = int(self.input_start_port.text() or 1)
        end_port = int(self.input_end_port.text() or 1024)

        try:
            ip = socket.gethostbyname(target)
        except socket.gaierror:
            self.output.append("[-] Invalid IP address or hostname.")
            return

        self.output.append(f"[+] Scanning {ip} from port {start_port} to {end_port}...\n")

        # Start scan in a separate thread to avoid freezing GUI
        threading.Thread(target=self.scan_ports, args=(ip, start_port, end_port), daemon=True).start()

    def scan_ports(self, ip, start_port, end_port):
        for port in range(start_port, end_port + 1):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(0.5)
                    result = s.connect_ex((ip, port))
                    if result == 0:
                        self.output.append(f"[+] Port {port} is OPEN")
            except Exception as e:
                self.output.append(f"[!] Error on port {port}: {e}")

        self.output.append("\n[+] Scan complete.")

if __name__ == "__main__":
    app = QApplication([])
    scanner = PortScanner()
    scanner.show()
    app.exec_()
