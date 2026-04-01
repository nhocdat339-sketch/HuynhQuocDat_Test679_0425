# main.py
import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.ecc import Ui_MainWindow
from cipher.ecc_cipher import ECCCipher

# Fix path để import đúng
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.cipher = ECCCipher()
        
        # Kết nối sự kiện nút bấm
        self.ui.btn_gen_keys.clicked.connect(self.on_generate_keys)
        self.ui.btn_sign.clicked.connect(self.on_sign)
        self.ui.btn_verify.clicked.connect(self.on_verify)
        
        # Cấu hình UI
        self.ui.txt_sign.setReadOnly(True)
        self.setWindowTitle("🔐 ECC Digital Signature")
        self.update_status("Sẵn sàng")

    def update_status(self, message):
        """Cập nhật status bar"""
        self.statusBar().showMessage(message)

    def on_generate_keys(self):
        """Xử lý nút Generate Keys"""
        success, message = self.cipher.generate_keys()
        
        if success:
            QMessageBox.information(self, "Success", message)
            self.update_status("Key pair đã tạo!")
        else:
            QMessageBox.critical(self, "Error", message)
            self.update_status("Lỗi tạo key")

    def on_sign(self):
        """Xử lý nút Sign"""
        message = self.ui.txt_info.toPlainText().strip()
        
        if not message:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập nội dung cần ký!")
            return
        
        success, status, signature = self.cipher.sign(message)
        
        if success:
            self.ui.txt_sign.setText(signature)
            QMessageBox.information(self, "Success", status)
            self.update_status("Đã ký số thành công")
        else:
            QMessageBox.critical(self, "Error", status)
            self.update_status("Lỗi ký số")

    def on_verify(self):
        """Xử lý nút Verify"""
        message = self.ui.txt_info.toPlainText().strip()
        signature = self.ui.txt_sign.toPlainText().strip()
        
        if not message or not signature:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập cả message và signature!")
            return
        
        success, status = self.cipher.verify(message, signature)
        
        if success:
            QMessageBox.information(self, "✅ Verified", status)
            self.update_status("Xác thực thành công")
        else:
            QMessageBox.warning(self, "❌ Invalid", status)
            self.update_status("Xác thực thất bại")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())