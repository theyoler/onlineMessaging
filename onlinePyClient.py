import socket
import threading

def recibir_mensajes(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("Se ha desconectado")
                break
            print("\nServidor:", data.decode())
        except:
            break

def enviar_mensajes(sock):
    while True:
        msg = input()
        try:
            sock.sendall(msg.encode())
        except:
            break

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ip_servidor = input("IP del servidor: ")
client_socket.connect((ip_servidor, 55000))

thread_recv = threading.Thread(target=recibir_mensajes, args=(client_socket,))
thread_send = threading.Thread(target=enviar_mensajes, args=(client_socket,))
thread_recv.start()
thread_send.start()

