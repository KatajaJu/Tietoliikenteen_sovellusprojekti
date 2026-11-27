import socket

SERVER_IP = "172.20.241.118"
SERVER_PORT = 20000
GROUPID = 9

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    s.connect(('172.20.241.118', SERVER_PORT))

    # Lähetetään ryhmänumero
    s.sendall(f"{GROUPID}\n".encode("utf-8"))

    received_data = b""

    while True:
        data = s.recv(1024)

        if not data:
            break

        received_data += data

    # Tallennetaan tiedostoon
    with open("datat.txt", "wb") as file:
        file.write(received_data)

    print("Data tallennettu tiedostoon datat.txt")
    print(received_data.decode("utf-8"))

except Exception as e:
    print("Virhe:", e)

finally:
    s.close()