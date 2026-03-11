## File Hash Checker (SHA-256)

A simple forensics tool for calculating SHA-256 hashes of suspicious files.

### Why use this?
In SOC analysis, you should never run a suspicious file. Instead, you calculate its hash and check it against global threat intelligence databases like VirusTotal.

### How to use:
```bash
python3 hash_checker.py path/to/suspicious_file.exe