import socket
target = input ("Enter Target (IP or website ):")

print ("f\nScanning target: {target}")
print("Scanning ports...\n")

for port in range(1, 1025):
    s = socket.socket(socket.AF_INET, 
                      socket.SOCK_STREAM)

    result = s.connect_ex((target, port))

    if result  ==0:
        print(f"port {port} o OPEN")
        s.close()
        Print("\nScan CompleteS")