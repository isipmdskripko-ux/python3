import socket
import threading

clients = []
clients_lock = threading.Lock()


# ➜ ДОБАВИЛИ: функция рассылки
def broadcast(message, sender=None):
    with clients_lock:
        for client in clients:
            if client != sender:
                try:
                    client.send(message.encode('utf-8'))
                except:
                    client.close()
                    clients.remove(client)


def handle_client(client_socket, client_address):
    print(f'Клиент {client_address} подключён')

    # ➜ ДОБАВИЛИ: приветствие
    client_socket.send('Добро пожаловать в чат!\n'.encode('utf-8'))

    # ➜ ДОБАВИЛИ: уведомление другим
    broadcast(f'Клиент {client_address} вошёл в чат\n', client_socket)

    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break

            message = data.decode('utf-8')
            print(f'От {client_address} пришло:', message)

            # ➜ ДОБАВИЛИ: рассылка всем
            broadcast(f'{client_address}: {message}', client_socket)

        except:
            break

    # ➜ отключение клиента
    with clients_lock:
        if client_socket in clients:
            clients.remove(client_socket)

    client_socket.close()
    print(f'Клиент {client_address} отключился')

    # ➜ ДОБАВИЛИ: уведомление об уходе
    broadcast(f'Клиент {client_address} вышел из чата\n')


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('127.0.0.1', 5001))
server_socket.listen()

print('Сервер ждёт подключения клиентов')

while True:
    client_socket, client_address = server_socket.accept()

    with clients_lock:
        clients.append(client_socket)

    thread = threading.Thread(
        target=handle_client,
        args=(client_socket, client_address),
        daemon=True
    )
    thread.start()
