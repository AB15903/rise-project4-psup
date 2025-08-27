
# port_scanner_using_python

## 📌 problem statement
Network ports are the entry points for communication between services. If they left open or vulnerable, ports can be exploited by the ATTACKERS. This project helps to identify open ports on network for basic security analysis.

---

## 🎯 Objective 
Build a python-based port scanner that detects the open TCP ports on a given IP address or domain name, with both:

1. **Command Line Interface (CLI)**
2. **Graphical User Interface (GUI)** using PyQt5

---


## 📁 PROJECT FOLDER STRUCTURE 

port-scanner-python/
├── port_scanner.py                # CLI version
├── port_scanner_gui.py           # PyQt5 GUI version ✅
├── requirements.txt
├── README.md
└── docs/
└── report.md                   # Detailed project explanation (optional)

---

## ⚙️ requirements

Install required modules using:

```bash
pip install -r requirements.txt


🖥️ COMMAND LINE VERSION 

Run with:

```bash

python port_scanner.py  --target example.com --start 1 --end 100

---

💡 PARAMETERS:

Arguments           Description                 Default
--target            Target IP or domain            -
--start             Starting port to scan          1
--end               Ending port to scan           1024


---

GUI Version:

```bash 
python port_scanner_gui.py   

Features:
1. Enter IP or domain, Start port and end port
2. Start scan with one click 
3. Display open ports in real-time
4. Non blocking interface using threds

---

📦 requirements.txt

PyQt5 => 5.15.0

(Note: No extra modules required for CLI version)

🧠 Future Enhancements

1. Export results to a file

2. Add service name detection (e.g., HTTP for port 80)

3. Add UDP port scanning

4. Use a progress bar or scanning stats

---

MIT License

Copyright (c) 2025 Anirudh B

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...

[License continues — you can generate the full version from GitHub if needed.]

---

## 🎓 Internship Submission Details

- Name: Anirudh B  
- Project Title: Port Scanner Using Python (CLI + GUI)  
- Internship Program: [ RISE 2.0 ]  
- Submitted To: [Tamizhan skills]  
- Submission Date: september 2025  

- 📧 Email: saianirudhbandari@gmail.com
- 🐙 GitHub: [AB15903](https://github.com/AB15903)


