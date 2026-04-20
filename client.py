import socket
import threading


def receive_messages(client_socket):
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                print('\nСервер отключился')
                break
            print('\nПолучено:', data.decode('utf-8'))
            print('Введите сообщение: ', end='')
        except:
            print('\nСервер отключился')
            break


def send_messages(client_socket):
    while True:
        try:
            message = input('Введите сообщение: ')
            client_socket.send(message.encode('utf-8'))
        except:
            break


client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 5001))

receive_thread = threading.Thread(
    target=receive_messages,
    args=(client_socket,)
)
receive_thread.start()

send_messages(client_socket)