from flask import Flask
import random

app = Flask(__name__)

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "There are only 10 kinds of people: those who understand binary and those who don't.",
    "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
    "Why was the JavaScript developer sad? Because he didn't Node how to Express himself.",
    "To understand recursion, you must first understand recursion.",
]


@app.route("/")
def index():
    joke = random.choice(JOKES)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Dev Jokes</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 700px; margin: 60px auto; padding: 0 20px; background: #f6f8fa; color: #24292f; }}
    .card {{ background: #fff; padding: 32px; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,.08); }}
    h1 {{ margin-top: 0; font-size: 1.6rem; }}
    p {{ font-size: 1.25rem; line-height: 1.5; }}
    a {{ display: inline-block; margin-top: 16px; color: #0969da; text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Random Dev Joke</h1>
    <p>{joke}</p>
    <a href="/">Another one</a>
  </div>
</body>
</html>"""


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
