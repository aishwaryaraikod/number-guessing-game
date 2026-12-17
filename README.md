# Number Guessing Game & Word Counter

A beginner-friendly Flask project with two tools: a session-based number guessing game and a `.txt` word counter.

## Features

- Guess a secret number from 1 to 100 with higher/lower hints and seven valid attempts.
- Earn a score based on how quickly you solve the game.
- Count total and unique words and view case-insensitive frequencies.
- Upload validation, clear error messages, and a 2 MB upload limit.
- Responsive dashboard layout for desktop and mobile.

## Run in VS Code

1. Open this project folder in VS Code.
2. Open **Terminal → New Terminal**.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS or Linux, use `python3 -m venv .venv` and `source .venv/bin/activate`.

4. Install Flask:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the application:

   ```powershell
   python app.py
   ```

6. Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

Stop the development server with **Ctrl+C**. For deployment, set a strong `SECRET_KEY` environment variable and run with a production WSGI server instead of Flask's development server.

## Project structure

```text
app.py
requirements.txt
README.md
templates/
  index.html
  word_counter.html
static/
  style.css
  script.js
```
