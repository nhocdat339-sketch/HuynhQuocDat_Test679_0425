from scapy.all import *
import socket

# Danh sách các cổng phổ biến
COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389]

def scan_common_ports(target_domain, timeout=2):
    """Quét các cổng phổ biến"""
    open_ports = []
    
    # Chuyển domain sang IP
    try:
        target_ip = socket.gethostbyname(target_domain)
        print(f"Target: {target_domain} -> {target_ip}")
    except socket.gaierror:
        print(f"Error: Cannot resolve {target_domain}")
        return []
    
    print(f"Đang quét các cổng phổ biến...")
    
    for port in COMMON_PORTS:
        # Tạo gói tin SYN
        response = sr1(
            IP(dst=target_ip)/TCP(dport=port, flags="S"), 
            timeout=timeout, 
            verbose=0
        )
        
        # Kiểm tra nếu có phản hồi SYN-ACK (cổng mở)
        if response and response.haslayer(TCP) and response[TCP].flags == 0x12:
            # Gửi RST để đóng kết nối lịch sự
            send(IP(dst=target_ip)/TCP(dport=port, flags="R"), verbose=0)
            open_ports.append(port)
            print(f"Port {port}: OPEN")
    
    return open_ports

def main():
    target_domain = input("Enter the target domain: ")
    open_ports = scan_common_ports(target_domain)
    
    print("\n" + "="*50)
    if open_ports:
        print("Open common ports found:")
        print(open_ports)
    else:
        print("No open common ports found.")
    print("="*50)

if __name__ == "__main__":
    main()