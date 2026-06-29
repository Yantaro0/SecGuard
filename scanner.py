import hashlib
import os
import time
import requests
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

def get_file_hash(file_path):
    """Calculates the SHA-256 hash of a given file."""
    if not os.path.exists(file_path):
        return None

    print(f"\n[*] Analyzing {os.path.basename(file_path)}...")
    sha256_hash = hashlib.sha256()
    
    try:
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        
        file_hash = sha256_hash.hexdigest()
        print(f"[+] Hash extracted: {file_hash}")
        return file_hash
    except Exception as e:
        print(f"[-] An unexpected error occurred: {e}")
        return None

def check_vt(file_hash, api_key):
    """Queries the VirusTotal API using the file hash."""
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
    headers = {
        "accept": "application/json",
        "x-apikey": api_key
    }
    
    print("[*] Querying VirusTotal database...")
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            stats = result['data']['attributes']['last_analysis_stats']
            malicious = stats['malicious']
            undetected = stats['undetected']
            
            print(f"[!] Result: {malicious} security vendors flagged as MALICIOUS, {undetected} vendors found it CLEAN.")
            if malicious > 0:
                print("[-] WARNING: This file is MALICIOUS!\n")
            else:
                print("[+] File appears to be CLEAN.\n")
                
        elif response.status_code == 404:
            print("[?] File Clean: This hash has never been reported to VirusTotal (Unknown File).\n")
        elif response.status_code == 401:
            print("[-] API Error: Invalid or unauthorized API key!\n")
        else:
            print(f"[-] Server Error: {response.status_code}\n")
                
    except Exception as e:
        print(f"[-] Connection error: {e}\n")

class NewFileHandler(FileSystemEventHandler):
    """Watches the target directory for new files."""
    def __init__(self, api_key):
        self.api_key = api_key

    def on_created(self, event):
        if not event.is_directory:
            print(f"\n[!] New file detected: {event.src_path}")
            time.sleep(1) # Wait for the file to be fully written to disk
            
            hash_sonucu = get_file_hash(event.src_path)
            if hash_sonucu:
                check_vt(hash_sonucu, self.api_key)

if __name__ == "__main__":
    # INSERT YOUR VIRUSTOTAL API KEY HERE
    API_KEY = "INSERT_YOUR_API_KEY_HERE" 
    
    print(r"""
     ____            ____                     _ 
    / ___|  ___  ___/ ___| _   _  __ _ _ __  __| |
    \___ \ / _ \/ __| |  _| | | |/ _` | '__/ _` |
     ___) |  __/ (__| |_| | |_| | (_| | | | (_| |
    |____/ \___|\___|\____|\__,_|\__,_|_|  \__,_|
        Real-Time Host Intrusion Detection System
    """)
    
    print("[*] Welcome to SecGuard HIDS")
    path_to_watch = input("[?] Enter the full path to monitor (e.g., C:\\Users\\Name\\Downloads)\n[?] Or press ENTER for current folder: ").strip()
    
    if not path_to_watch:
        path_to_watch = "." 
        
    if not os.path.exists(path_to_watch):
        print("\n[-] Error: The specified directory does not exist! Press ENTER to exit...")
        input()
        exit()
    
    print(f"\n[*] System Active. Guard is watching the '{os.path.abspath(path_to_watch)}' directory...")
    print("[*] Keep this window open. Press Ctrl+C to exit.\n")
    
    event_handler = NewFileHandler(API_KEY)
    observer = Observer()
    observer.schedule(event_handler, path_to_watch, recursive=False)
    observer.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n[!] System stopped.")
    observer.join()