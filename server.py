import socket

# Define constants
IP = "0.0.0.0"  # Listen on all available interfaces
PORT = 9999

# Create a UDP socket
# AF_INET = IPv4, SOCK_DGRAM = UDP
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((IP, PORT))

print(f"UDP Server active on {IP}:{PORT}")

while True:
    # Buffer size is 1024 bytes
    data, addr = sock.recvfrom(1024)
    print(f"Received message from {addr}: {data.decode()}")
    
    # Send a response back to prove bidirectional flow
    response = b"ACK: Data Received"
    sock.sendto(response, addr)