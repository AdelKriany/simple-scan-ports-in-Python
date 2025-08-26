import socket
import json
import threading

def grabBanner(sock):
    sock.settimeout(2)
    try:
        return sock.recv(1024).decode().strip()
    except:
        return ""

def scan_port(ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    try:
        sock.connect((ip, port))
        banner=grabBanner(sock)
        
        return True
    except:
        return False
    finally:
        sock.close()
def main():
    ip = input("Enter target IP: ")
    start_port = int(input("Enter start port: "))
    
    end_port = int(input("Enter end port: "))
   
    results = {"target": ip, "open_ports": []}

    

    print(f"\nScanning {ip} from port {start_port} to {end_port}...\n")

    for port in range(start_port, end_port + 1):
        if scan_port(ip, port):
            print(f"[+] Port {port} is OPEN")
            results["open_ports"].append(port)

        else:
            print(f"[-] Port {port} is CLOSED")

    
if __name__ == "__main__":
    main()
