import sys
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.rsa import Ui_MainWindow


class MyApp(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.base_url = "http://127.0.0.1:5000/api/rsa"

        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    # GENERATE KEYS
    def call_api_gen_keys(self):

        try:
            response = requests.get(
                self.base_url + "/generate_keys",
                timeout=30
            )

            if response.status_code == 200:
                QMessageBox.information(
                    self, "Success",
                    "Keys generated successfully"
                )
            else:
                self.show_api_error(response)

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Error", str(e))

    # ENCRYPT
    def call_api_encrypt(self):

        payload = {
            "message": self.ui.txt_plain_text.toPlainText(),
            "key_type": "public"
        }

        try:
            response = requests.post(
                self.base_url + "/encrypt",
                json=payload,
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()

                self.ui.txt_cipher_text.setPlainText(
                    data["encrypted_message"]
                )

                QMessageBox.information(
                    self, "Success",
                    "Encrypted Successfully"
                )
            else:
                self.show_api_error(response)

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Error", str(e))

    # DECRYPT
    def call_api_decrypt(self):

        payload = {
            "ciphertext": self.ui.txt_cipher_text.toPlainText().strip(),
            "key_type": "private"
        }

        try:
            response = requests.post(
                self.base_url + "/decrypt",
                json=payload,
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()

                self.ui.txt_plain_text.setPlainText(
                    data["decrypted_message"]
                )

                QMessageBox.information(
                    self, "Success",
                    "Decrypted Successfully"
                )
            else:
                self.show_api_error(response)

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Error", str(e))

    # SIGN
    def call_api_sign(self):

        payload = {
            "message": self.ui.txt_info.toPlainText()
        }

        try:
            response = requests.post(
                self.base_url + "/sign",
                json=payload,
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()

                self.ui.txt_sign.setPlainText(
                    data["signature"]
                )

                QMessageBox.information(
                    self, "Success",
                    "Signed Successfully"
                )
            else:
                self.show_api_error(response)

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Error", str(e))

    # VERIFY
    def call_api_verify(self):

        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_sign.toPlainText().strip()
        }

        try:
            response = requests.post(
                self.base_url + "/verify",
                json=payload,
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()

                if data["is_verified"]:
                    QMessageBox.information(
                        self, "Success",
                        "Signature is valid"
                    )
                else:
                    QMessageBox.warning(
                        self, "Warning",
                        "Signature is invalid"
                    )
            else:
                self.show_api_error(response)

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Error", str(e))

    # API ERROR
    def show_api_error(self, response):

        QMessageBox.warning(
            self,
            "API Error",
            f"HTTP Status: {response.status_code}\n"
            "Check the Flask Server terminal."
        )


# MAIN FUNCTION
if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MyApp()
    window.show()

    sys.exit(app.exec_())
