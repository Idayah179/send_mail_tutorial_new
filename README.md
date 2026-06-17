# Birthday Email Sender

A small Python project that reads a birthday message template, personalizes it, converts it into a polished HTML email, and sends it using Gmail SMTP.

## What this project does

The program:
- loads your email credentials from a `.env` file,
- reads the birthday message template,
- replaces placeholders such as `{name}` and `[Your Name]`,
- generates a styled HTML birthday email,
- sends the message to the recipient.

## Project structure

- [app.py](app.py) — the main script that runs the full workflow.
- [build_html.py](build_html.py) — builds the HTML email layout.
- [send.py](send.py) — sends the email using SMTP.
- [utils.py](utils.py) — loads environment variables and handles file reading/modification.
- [data/Birthday_Wish_Template.txt](data/Birthday_Wish_Template.txt) — the message template used for the birthday email.
- [data/products.csv](data/products.csv) — sample product data included in the repo; it is not used by the current email flow.
- [main.ipynb](main.ipynb) — optional notebook for experimenting with the code.

## Example output

The email output is styled as a colorful birthday card with a greeting banner and a clean HTML layout.

![Birthday email preview](WhatsApp%20Image%202026-06-17%20at%2013.03.35.jpeg)

## Setup

1. Make sure Python is installed.
2. Install the required package:
   ```bash
   pip install python-dotenv
   ```
3. Create a `.env` file in the project root with your email credentials:
   ```env
   my_email=your_email@gmail.com
   my_password=your_app_password
   ```

> For Gmail, use an App Password instead of your normal account password.

## How the code works

- [utils.py](utils.py) loads the environment values and reads/writes message content.
- [build_html.py](build_html.py) converts the text message into a visually styled HTML body.
- [send.py](send.py) creates the email message and sends it through SMTP.
- [app.py](app.py) connects everything together and runs the process.

## Usage

Run the script with:

```bash
python app.py
```

This will:
1. read the birthday template,
2. personalize the message,
3. create the HTML email,
4. send it to the target address.

## Notes

- The script currently uses the hardcoded recipient in [app.py](app.py).
- You can change the names, subject, and recipient email there if needed.
- If you want to reuse the project for a different email type, the same structure can be adapted easily.
