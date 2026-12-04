
from flask import Flask, render_template, request
from markupsafe import escape
from cipher.caesar import CaesarCipher

app = Flask(__name__)


# HOME PAGE
@app.route("/")
def home():
    return render_template('index.html')


# CAESAR CIPHER
@app.route("/caesar")
def caesar():
    return render_template('caesar.html')


@app.route("/encrypt", methods=["POST"])
def caesar_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])

    Caesar = CaesarCipher()
    encrypted_text = Caesar.encrypt_text(text, key)

    return (
        f"text: {escape(text)}<br/>"
        f"key: {key}<br/>"
        f"encrypted text: {escape(encrypted_text)}"
    )


@app.route("/decrypt", methods=["POST"])
def caesar_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])

    Caesar = CaesarCipher()
    decrypted_text = Caesar.decrypt_text(text, key)

    return (
        f"text: {escape(text)}<br/>"
        f"key: {key}<br/>"
        f"decrypted text: {escape(decrypted_text)}"
    )


# Main function
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=True)
