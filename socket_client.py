
import socket

SERVER_IP = "172.20.241.9"
SERVER_PORT = 20000

GROUP_ID = 9

OUTPUT_FILE = "received_data.txt"

try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client_socket.settimeout(30)

    print(f"Connecting to {SERVER_IP}:{SERVER_PORT}...")

    client_socket.connect((SERVER_IP, SERVER_PORT))

    print("Connected successfully!")

    request = f"{GROUP_ID}\n"
    client_socket.sendall(request.encode("utf-8"))

    print(f"Requested data for group ID: {GROUP_ID}")

    received_data = b""

    while True:
        data = client_socket.recv(4096)

        if not data:
            break

        received_data += data

    client_socket.close()

    with open(OUTPUT_FILE, "wb") as file:
        file.write(received_data)

    print(f"Data saved to {OUTPUT_FILE}")
    print(f"Total bytes received: {len(received_data)}")

except socket.timeout:
    print("Connection timed out.")

except ConnectionRefusedError:
    print("Connection refused. Check server IP and port.")

except OSError as error:
    print(f"Socket error: {error}")
