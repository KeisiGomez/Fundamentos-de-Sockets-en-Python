import socket

HOST = '127.0.0.1'
PORT = 65433

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    mensaje = "Hola, esto es un datagrama UDP"
    s.sendto(mensaje.encode(), (HOST, PORT))
    
    data, addr = s.recvfrom(1024)
    print(f"Respuesta desde {addr}: {data.decode()}")