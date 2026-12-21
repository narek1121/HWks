import csv
import io
import json
import random
import re
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

page = Path(__file__).with_name("index.html")
pattern = r"(?<![\w'’-])[A-Za-z]+(?:['’-][A-Za-z]+)*(?![\w'’-])"


def generate(text, count):
    words = {}
    for match in re.finditer(pattern, text):
        word = match.group().lower()
        if len(word) >= 4:
            # одно слово не попадет в задание два раза
            words[word] = match.span()

    if not words:
        raise ValueError("Добавь английские слова длиной от 4 символов.")

    gaps = random.sample(list(words.values()), min(count, len(words)))
    # После случайного выбора возвращаем пропуски в порядке чтения.
    gaps.sort()
    return {"text": text, "gaps": gaps}


def prepare(task):
    text = task["text"]
    gaps = task["gaps"]
    if not isinstance(text, str) or not isinstance(gaps, list) or not 1 <= len(gaps) <= 10:
        raise ValueError

    parts = []
    answers = []
    start = 0
    for left, right in gaps:
        if not start <= left < right <= len(text):
            raise ValueError
        word = text[left:right]
        if not re.fullmatch(pattern, word):
            raise ValueError
        # Пробелы и знаки препинания остаются между полями ввода.
        parts.append(text[start:left])
        answers.append(word)
        start = right
    parts.append(text[start:])
    return parts, answers


def check(answers, guesses):
    rows = []
    for i, answer in enumerate(answers):
        guess = guesses[i].strip()
        # Регистр важен в ключе, но при проверке его не учитываем.
        correct = guess.lower() == answer.lower()
        rows.append([i + 1, guess, answer, correct])
    return rows


def make_csv(rows):
    # собираем таблицу в памяти, чтобы сразу отдать ее браузеру
    file = io.StringIO()
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["Номер", "Ответ", "Ключ", "Верно"])
    for number, guess, answer, correct in rows:
        if guess.startswith(("=", "+", "-", "@")):
            guess = "'" + guess
        writer.writerow([number, guess, answer, correct])
    return file.getvalue().encode("utf-8-sig")


class Handler(BaseHTTPRequestHandler):
    def send(self, content, mime, status=200):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == "/":
            self.send(page.read_bytes(), "text/html; charset=utf-8")
        else:
            self.send_error(404)

    def do_POST(self):
        try:
            size = int(self.headers["Content-Length"])
            if not 0 < size <= 1000000:
                raise ValueError
            data = json.loads(self.rfile.read(size))
            if self.path == "/generate":
                task = generate(data["text"], int(data["count"]))
            else:
                task = data["task"]
            parts, answers = prepare(task)
            if self.path in ("/check", "/csv"):
                rows = check(answers, data["guesses"])
                if self.path == "/csv":
                    self.send(make_csv(rows), "text/csv; charset=utf-8")
                    return
                result = rows
            else:
                result = {"task": task, "parts": parts}
            self.send(json.dumps(result, ensure_ascii=False).encode(), "application/json")
        except (ValueError, KeyError, TypeError, IndexError, AttributeError):
            self.send("Проверь текст или формат файла упражнения.".encode(), "text/plain", 400)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 0), Handler)
    url = f"http://127.0.0.1:{server.server_port}/"
    print("Gapfill Studio:", url, flush=True)
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
