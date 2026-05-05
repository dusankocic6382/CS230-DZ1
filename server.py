import socket
HOST = 'localhost'
PORT = 8080

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Server up at port {PORT}")

while True:
    conn, addr = server.accept()
    with conn:
        deo = conn.recv(1024).decode().strip()
        print(f"primljeno od klijenta : '{deo}' ")

        with open("imena.txt") as f:
            imena = [line.strip() for line in f]

        rezultat = [ime for ime in imena if deo.lower() in ime.lower()]

        odgovor = "\n".join(rezultat) if rezultat else "Nema rezultata"
        conn.sendall(odgovor.encode())