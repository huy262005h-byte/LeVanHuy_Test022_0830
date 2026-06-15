import os
import sys

# Thiết lập đường dẫn QT platform plugin (nếu cần)
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'platforms'))

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.railfence import Ui_Form
from cipher.railfence.railfence_cipher import RailFenceCipher
import requests

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        
        self.cipher = RailFenceCipher()
        
        self.ui.btn_encrypt.clicked.connect(self.call_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_decrypt)
        
    def call_encrypt(self):
        text = self.ui.txt_plain_text.toPlainText()
        key_str = self.ui.txt_key.text()
        
        if not text:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập văn bản cần mã hóa!")
            return
            
        try:
            key = int(key_str)
            if key < 2:
                raise ValueError()
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Khóa (Rails) phải là số nguyên >= 2!")
            return

        # Thử gọi API trước, nếu thất bại thì tính toán offline
        url = "http://127.0.0.1:5001/api/railfence/process"
        payload = {
            "action": "encrypt",
            "text": text,
            "key": key
        }
        try:
            response = requests.post(url, json=payload, timeout=2)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_cipher_text.setText(data["result"])
                QMessageBox.information(self, "Thành công", "Mã hóa thành công (qua API)!")
                return
        except Exception:
            pass

        # Tính toán offline nếu API lỗi hoặc không kết nối được
        result = self.cipher.rail_fence_encrypt(text, key)
        self.ui.txt_cipher_text.setText(result)
        QMessageBox.information(self, "Thành công", "Mã hóa thành công (Offline)!")

    def call_decrypt(self):
        text = self.ui.txt_cipher_text.toPlainText()
        key_str = self.ui.txt_key.text()
        
        if not text:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập văn bản cần giải mã!")
            return
            
        try:
            key = int(key_str)
            if key < 2:
                raise ValueError()
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Khóa (Rails) phải là số nguyên >= 2!")
            return

        # Thử gọi API trước, nếu thất bại thì tính toán offline
        url = "http://127.0.0.1:5001/api/railfence/process"
        payload = {
            "action": "decrypt",
            "text": text,
            "key": key
        }
        try:
            response = requests.post(url, json=payload, timeout=2)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_plain_text.setText(data["result"])
                QMessageBox.information(self, "Thành công", "Giải mã thành công (qua API)!")
                return
        except Exception:
            pass

        # Tính toán offline nếu API lỗi hoặc không kết nối được
        result = self.cipher.rail_fence_decrypt(text, key)
        self.ui.txt_plain_text.setText(result)
        QMessageBox.information(self, "Thành công", "Giải mã thành công (Offline)!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
