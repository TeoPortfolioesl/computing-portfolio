# Python Cybersecurity Toolkit

A command-line cybersecurity toolkit built in Python as part of a Computing Portfolio Project. The toolkit demonstrates practical cybersecurity concepts across three modules.

---

## Modules

### 1. Password Strength Analyser
Evaluates the strength of a given password based on:
- Length (8, 12, and 16+ character thresholds)
- Presence of uppercase and lowercase letters
- Presence of numbers
- Presence of special characters
- Detection of common passwords
- Detection of repeated characters and sequential patterns

Returns a rating of **Very Weak / Weak / Moderate / Strong / Very Strong** along with specific feedback for improvement.

---

### 2. Port Scanner
A network port scanner built using Python's built-in `socket` library.

Features:
- Resolves hostnames to IP addresses
- Scans a user-defined port range
- Identifies open ports and their common associated services (HTTP, SSH, FTP, etc.)
- Progress indicator for larger scans
- Scan duration report

> ⚠️ **Important:** Only use this tool on hosts you own or have explicit written permission to scan. Unauthorised port scanning may be illegal.

---

### 3. Caesar Cipher Tool
Demonstrates a foundational cryptography concept — the Caesar cipher — which shifts each letter in a message by a fixed number of positions.

Features:
- **Encrypt** a message with a chosen shift value
- **Decrypt** a message if the shift is known
- **Brute-force** mode — tries all 25 possible shifts to crack an unknown cipher

---

## Requirements

- Python 3.6 or higher
- No third-party libraries required — uses Python standard library only

---

## How to Run

1. Make sure Python 3 is installed on your machine.
2. Open a terminal and navigate to the `cybersecurity_toolkit` folder.
3. Run the toolkit:

```bash
python main.py
```

4. Use the menu to select a tool and follow the on-screen prompts.

---

## Project Structure

```
cybersecurity_toolkit/
│
├── main.py                  # Main entry point and menu
├── password_analyser.py     # Password Strength Analyser module
├── port_scanner.py          # Port Scanner module
├── caesar_cipher.py         # Caesar Cipher Tool module
├── requirements.txt         # Dependencies (none required)
└── README.md                # Project documentation
```

---

## Author

**Teo**  
Computing Portfolio Project  
Module: Professional Development in Computing
