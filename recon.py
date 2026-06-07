import subprocess
import requests
import sys
import socket

def dns_lookup(domain):
    print(f"\n=== DNS RECORDS: {domain} ===")
    result = subprocess.run(["nslookup", domain], capture_output=True, text=True)
    print(result.stdout)

def ip_info(ip):
    print(f"\n=== IP INFO: {ip} ===")
    response = requests.get(f"https://ipinfo.io/{ip}")
    data = response.json()
    for key, value in data.items():
        print(f"{key}: {value}")

def get_ip(domain):
    return socket.gethostbyname(domain)

def dns_records(domain):
    print(f"\n=== MX RECORDS: {domain} ===")
    result = subprocess.run(["nslookup", "-type=MX", domain], capture_output=True, text=True)
    print(result.stdout)
    
    print(f"\n=== TXT RECORDS: {domain} ===")
    result = subprocess.run(["nslookup", "-type=TXT", domain], capture_output=True, text=True)
    print(result.stdout)


domain = sys.argv[1]
dns_lookup(domain)
ip = get_ip(domain)
ip_info(ip)
dns_records(domain)
