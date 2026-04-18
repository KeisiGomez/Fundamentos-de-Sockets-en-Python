import socket

HOST = '127.0.0.1'
PORT = 65433

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    print(f"Servidor UDP esperando en {HOST}:{PORT}...")
    
    while True:
        data, addr = s.recvfrom(1024)
        print(f"Mensaje de {addr}: {data.decode()}")
        
        respuesta = "Eco UDP: " + data.decode()
        s.sendto(respuesta.encode(), addr)
        break 