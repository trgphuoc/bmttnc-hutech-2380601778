
import sys
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.ecc import Ui_MainWindow


class MyApp(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.base_url = "http://127.0.0.1:5000/api/ecc"

        self.ui.btn_gen_keys.clicked.connect(
            self.call_api_gen_keys
        )

        self.ui.btn_sign.clicked.connect(
            self.call_api_sign
        )

        self.ui.btn_verify.clicked.connect(
            self.call_api_verify
        )

    # GENERATE KEYS
    def call_api_gen_keys(self):

        try:
            response = requests.get(
                self.base_url + "/generate_keys",
                timeout=30
            )

            if response.status_code == 200:

                data = response.json()

                self.ui.txt_sign.clear()

                QMessageBox.information(
                    self, "Success", data["message"]
                )

            else:
                self.show_api_error(response)

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Error", str(e))

    # SIGN
    def call_api_sign(self):

        message = self.ui.txt_info.toPlainText()

        if not message.strip():
            QMessageBox.warning(
                self, "Warning",
                "Please enter information"
            )
            return

        payload = {
            "message": message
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

        message = self.ui.txt_info.toPlainText()
        signature = self.ui.txt_sign.toPlainText().strip()

        if not message.strip() or not signature:
            QMessageBox.warning(
                self, "Warning",
                "Please enter information and signature"
            )
            return

        try:
            bytes.fromhex(signature)

        except ValueError:
            QMessageBox.warning(
                self, "Warning",
                "Invalid signature format"
            )
            return

        payload = {
            "message": message,
            "signature": signature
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
