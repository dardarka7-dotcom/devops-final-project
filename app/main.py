from http.server import BaseHTTPRequestHandler, HTTPServer


def calculate_average(grades):
    if not grades:
        return 0
    return round(sum(grades) / len(grades), 2)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Healthy")
        else:
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            avg = calculate_average([90, 95, 100])
            html = f"<h1>Электронный журнал (DevOps Final)</h1><p>Средний балл: {avg}</p>"
            self.wfile.write(html.encode("utf-8"))


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), Handler)
    server.serve_forever()
