import socket

HOST = "localhost"
PORT = 8080
deo = input("Unesite deo korisnickog imena: ")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(deo.encode())
    odgovor = s.recv(4096).decode()
    print("Rezultati sa servera:")
    print(odgovor)