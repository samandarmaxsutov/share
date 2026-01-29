import socket
import time

# Target configuration
TARGET_IP = "127.0.0.1" # Change this to your Server's IP
PORT = 9999
MESSAGE = b"Legitimate UDP traffic payload"

# Create socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(2) # Don't wait forever

try:
    print(f"Sending data to {TARGET_IP}:{PORT}...")
    
    # Send data
    sock.sendto(MESSAGE, (TARGET_IP, PORT))
    
    # Wait for acknowledgment
    data, server = sock.recvfrom(1024)
    print(f"Server replied: {data.decode()}")

except socket.timeout:
    print("Request timed out. (Maybe dropped by the anti-DDoS?)")
finally:
    sock.close()