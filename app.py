from flask import Flask, request, jsonify
from Crypto.Cipher import AES
import base64
import os


app = Flask(__name__)


def pad(data):
    return data + b'\0' * (AES.block_size - len(data))
def encrypt(key, plaintext):
    plaintext = pad(plaintext.encode())
    cipher = AES.new(key.encode(), AES.MODE_ECB)
    encrypted = cipher.encrypt(plaintext)
    return base64.b64encode(encrypted).decode()


@app.route("/encrypt", methods=["POST"])
def encrypt_api():
    data = resquest.json
    if "key" not in data or "plaintext" not in data:
        abort(400)
    return jsonify({
        "ciphertext": encrypt(data["key"], data["plaintext"])
   })


@app.route("/")
def home ():
    return"AES Cloud Encryption Service is Running!"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000) 
