import socket

def main():
    # Запрашиваем у пользователя IP-адрес и порт
    ip_address = input("Введите IP-адрес: ")
    port = int(input("Введите порт: "))

    # Создаем сокет
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Привязываем сокет к IP-адресу и порту
    server_socket.bind((ip_address, port))

    # Начинаем прослушивать подключения
    server_socket.listen(5)
    print(f"Сервер запущен и ожидает подключения на {ip_address}:{port}")

    while True:
        # Принимаем подключение от клиента
        client_socket, addr = server_socket.accept()
        print(f"Подключение установлено с {addr}")

        # Обрабатываем данные от клиента
        data = client_socket.recv(1024)
        print(f"Принятые данные: {data.decode()}")

        # Отправляем ответ клиенту
        response = "Сервер получил данные!"
        client_socket.send(response.encode())

        # Закрываем соединение с клиентом
        client_socket.close()

if __name__ == "__main__":
    main()
