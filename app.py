"""SchoolGo: a Flask chatbot for school and university topics."""

import os

from flask import Flask, render_template, send_from_directory, request
import openai

from config import OPENAI_API_KEY

app = Flask(__name__)
openai.api_key = OPENAI_API_KEY


def ask_gpt(text):
    """Ask the GPT model a question and return its reply text."""
    prompt = (
        f"User: {text}\n"
        "“SchoolGo is a chatbot who is an expert on various topics "
        "covered in schools and universities. The bot is very "
        "conversational and funny. SchoolGo:”"
    )
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=100,
            stop="\nUser:",
            temperature=0.2,
            top_p=1.0,
            frequency_penalty=0.0,
            presence_penalty=0.0,
        )
        message = response.choices[0].text.strip()
        return message
    except Exception as exc:  # pylint: disable=broad-exception-caught
        print(f"Error: {exc}")
        return "Sorry, I couldn't understand you. Can you please rephrase your question?"


@app.route('/')
def home():
    """Render the home page."""
    return render_template('index.html')


@app.route('/ask', methods=['POST'])
def predict():
    """Answer a question posted from the chat form."""
    text = request.form['text']
    response = ask_gpt(text)
    return response


@app.route('/reset', methods=['POST'])
def reset():
    """Render the home page again to reset the chat view."""
    return render_template('index.html')


@app.route('/favicon.ico')
def favicon():
    """Serve the site favicon."""
    return send_from_directory(
        os.path.join(app.root_path, 'static'),
        'favicon.ico',
        mimetype='image/vnd.microsoft.icon',
    )


if __name__ == '__main__':
    app.run(debug=True)

