import socket

HOST = '127.0.0.1'  
PORT = 65432       

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Servidor TCP esperando en {HOST}:{PORT}...")
    
    conn, addr = s.accept()
    with conn:
        print(f"Conectado por: {addr}")
        data = conn.recv(1024)
        if data:
            print(f"Mensaje recibido: {data.decode()}")
            respuesta = "Mensaje TCP recibido con éxito"
            conn.sendall(respuesta.encode())
            print("Respuesta enviada.")