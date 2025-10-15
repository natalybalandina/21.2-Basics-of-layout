# Импорт встроенной библиотеки для работы веб-сервера
from http.server import BaseHTTPRequestHandler, HTTPServer
import os

# Определим настройки запуска
hostName = "localhost"  # Адрес для доступа по сети
serverPort = 8080  # Порт для доступа по сети


class MyServer(BaseHTTPRequestHandler):
    """
        Специальный класс, который отвечает за обработку входящих запросов от клиентов
    """

    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """
        try:
            if self.path == "/contacts":  # Обработчик для конкретного пути
                self.send_response(200)  # Отправка кода ответа
                self.send_header("Content-type", "text/html")  # Отправка типа данных
                self.end_headers()  # Завершение формирования заголовков ответа

                # Определяем путь к файлу contacts.html
                file_path = os.path.join(os.getcwd(), "contacts.html")
                with open(file_path, "rb") as file:
                    html_content = file.read()
                self.wfile.write(html_content)  # Отправка HTML-контента
            else:
                self.send_response(404)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(bytes("<html><body><h1>404: Page not found</h1></body></html>", "utf-8"))

        except FileNotFoundError:
            self.send_response(404)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(bytes("<html><body><h1>404: Page not found</h1></body></html>", "utf-8"))

    def do_POST(self):
        """ Метод для обработки входящих POST-запросов """
        content_length = int(self.headers['Content-Length'])  # Получаем длину контента
        body = self.rfile.read(content_length)  # Читаем тело запроса
        print("Received POST data:", body.decode("utf-8"))  # Декодируем данные в строку и выводим

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(bytes("<html><body><h1>Form submitted successfully!</h1></body></html>", "utf-8"))


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        # Старт веб-сервера в бесконечном цикле прослушивания входящих запросов
        webServer.serve_forever()
    except KeyboardInterrupt:
        # Корректный способ остановить сервер в консоли через сочетание клавиш Ctrl + C
        pass

    # Корректная остановка веб-сервера
    webServer.server_close()
    print("Server stopped.")
