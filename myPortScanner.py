import socket
print("Simple Port Scanner")

ipaddress=input("enter the IP address= ")
startport=int(input("Starting Port= "))
endport=int(input("Ending Port= "))

print("\n...SCANNING...\n")

for port in range (startport , endport + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((ipaddress,port))

    if result == 0:
        print("Port",port,"is OPEN")
    s.close()

print("\nSCAN FINISHED\n")        

