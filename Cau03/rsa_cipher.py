import os
import sys

# Thiết lập đường dẫn QT platform plugin (nếu cần)
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'platforms'))

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QWidget
from ui.rsa import Ui_Form
import requests

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)
        
    def call_api_gen_keys(self):
        url = "http://127.0.0.1:5000/api/rsa/generate_keys"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                QMessageBox.information(self, "Thông báo", data["message"])
            else:
                QMessageBox.critical(self, "Lỗi", "Không thể sinh khóa (Lỗi từ API Server)")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Lỗi kết nối", f"Không thể kết nối đến API: {str(e)}")

    def call_api_encrypt(self):
        message = self.ui.txt_plain_text.toPlainText()
        if not message.strip():
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập Plain Text cần mã hóa!")
            return

        url = "http://127.0.0.1:5000/api/rsa/encrypt"
        payload = {
            "message": message,
            "key_type": "public"
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_cipher_text.setText(data["encrypted_message"])
                QMessageBox.information(self, "Thông báo", "Encrypted Successfully")
            else:
                QMessageBox.critical(self, "Lỗi", "Mã hóa thất bại (Lỗi từ API Server)")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Lỗi kết nối", f"Không thể kết nối đến API: {str(e)}")

    def call_api_decrypt(self):
        ciphertext = self.ui.txt_cipher_text.toPlainText()
        if not ciphertext.strip():
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập Cipher Text cần giải mã!")
            return

        url = "http://127.0.0.1:5000/api/rsa/decrypt"
        payload = {
            "ciphertext": ciphertext,
            "key_type": "private"
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_plain_text.setText(data["decrypted_message"])
                QMessageBox.information(self, "Thông báo", "Decrypted Successfully")
            else:
                QMessageBox.critical(self, "Lỗi", "Giải mã thất bại (Lỗi từ API Server)")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Lỗi kết nối", f"Không thể kết nối đến API: {str(e)}")

    def call_api_sign(self):
        message = self.ui.txt_info.toPlainText()
        if not message.strip():
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập Information cần ký!")
            return

        url = "http://127.0.0.1:5000/api/rsa/sign"
        payload = {
            "message": message,
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_sign.setText(data["signature"])
                QMessageBox.information(self, "Thông báo", "Signed Successfully")
            else:
                QMessageBox.critical(self, "Lỗi", "Ký số thất bại (Lỗi từ API Server)")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Lỗi kết nối", f"Không thể kết nối đến API: {str(e)}")

    def call_api_verify(self):
        message = self.ui.txt_info.toPlainText()
        signature = self.ui.txt_sign.toPlainText()
        if not message.strip() or not signature.strip():
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập đầy đủ Information và Signature để xác minh!")
            return

        url = "http://127.0.0.1:5000/api/rsa/verify"
        payload = {
            "message": message,
            "signature": signature
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                if data["is_verified"]:
                    QMessageBox.information(self, "Thông báo", "Verified Successfully")
                else:
                    QMessageBox.warning(self, "Thông báo", "Verified Fail")
            else:
                QMessageBox.critical(self, "Lỗi", "Xác minh thất bại (Lỗi từ API Server)")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Lỗi kết nối", f"Không thể kết nối đến API: {str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())