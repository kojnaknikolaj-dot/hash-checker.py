import hashlib
import sys
import os

def calculate_sha256(file_path):
    """Calculates the SHA-256 hash of a given file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 hash_checker.py <file_path>")
        sys.exit(1)

    path = sys.argv[1]
    if os.path.isfile(path):
        file_hash = calculate_sha256(path)
        print(f"[*] File: {path}")
        print(f"[*] SHA-256: {file_hash}")
        print(f"[*] Copy this hash to VirusTotal to check for threats.")
    else:
        print(f"[!] Error: {path} is not a valid file.")