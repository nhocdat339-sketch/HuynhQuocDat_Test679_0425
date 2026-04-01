# transposition_ui.py

import tkinter as tk
from tkinter import messagebox
from transposition_cipher import TranspositionCipher

class TranspositionUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Transposition Cipher - Mã hoá & Giải mã")
        self.root.geometry("600x500")
        self.cipher = TranspositionCipher()
        
        # Tạo các widget
        self.create_widgets()
    
    def create_widgets(self):
        # Tiêu đề
        title_label = tk.Label(
            self.root, 
            text="TRANSPOSITION CIPHER", 
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)
        
        # Frame nhập liệu
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10, padx=20, fill="x")
        
        # Text input
        tk.Label(input_frame, text="Văn bản:").grid(row=0, column=0, sticky="w", pady=5)
        self.text_entry = tk.Entry(input_frame, width=50)
        self.text_entry.grid(row=0, column=1, pady=5, padx=10)
        
        # Key input
        tk.Label(input_frame, text="Khoá (key):").grid(row=1, column=0, sticky="w", pady=5)
        self.key_entry = tk.Entry(input_frame, width=20)
        self.key_entry.grid(row=1, column=1, sticky="w", pady=5, padx=10)
        
        # Frame nút bấm
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        self.encrypt_btn = tk.Button(
            button_frame, 
            text="🔒 Mã hoá", 
            command=self.encrypt_text,
            bg="#4CAF50",
            fg="white",
            width=15,
            height=2
        )
        self.encrypt_btn.grid(row=0, column=0, padx=10)
        
        self.decrypt_btn = tk.Button(
            button_frame, 
            text="🔓 Giải mã", 
            command=self.decrypt_text,
            bg="#2196F3",
            fg="white",
            width=15,
            height=2
        )
        self.decrypt_btn.grid(row=0, column=1, padx=10)
        
        self.clear_btn = tk.Button(
            button_frame, 
            text="🗑️ Xoá", 
            command=self.clear_text,
            bg="#f44336",
            fg="white",
            width=15,
            height=2
        )
        self.clear_btn.grid(row=0, column=2, padx=10)
        
        # Frame kết quả
        result_frame = tk.Frame(self.root)
        result_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(result_frame, text="Kết quả:").pack(anchor="w")
        
        self.result_text = tk.Text(result_frame, height=10, width=60)
        self.result_text.pack(pady=5, fill="both", expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(self.result_text)
        scrollbar.pack(side="right", fill="y")
        self.result_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.result_text.yview)
        
        # Status bar
        self.status_label = tk.Label(
            self.root, 
            text="Sẵn sàng", 
            bd=1, 
            relief=tk.SUNKEN, 
            anchor=tk.W
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
    
    def encrypt_text(self):
        """Xử lý mã hoá"""
        try:
            text = self.text_entry.get()
            key = int(self.key_entry.get())
            
            if not text:
                messagebox.showwarning("Cảnh báo", "Vui lòng nhập văn bản!")
                return
            
            if key <= 0:
                messagebox.showerror("Lỗi", "Khoá phải lớn hơn 0!")
                return
            
            encrypted = self.cipher.encrypt(text, key)
            
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, encrypted)
            
            self.status_label.config(text=f"Đã mã hoá thành công! Độ dài: {len(encrypted)}")
            
        except ValueError as e:
            messagebox.showerror("Lỗi", f"Khoá không hợp lệ: {e}")
            self.status_label.config(text="Lỗi mã hoá")
    
    def decrypt_text(self):
        """Xử lý giải mã"""
        try:
            text = self.text_entry.get()
            key = int(self.key_entry.get())
            
            if not text:
                messagebox.showwarning("Cảnh báo", "Vui lòng nhập văn bản!")
                return
            
            if key <= 0:
                messagebox.showerror("Lỗi", "Khoá phải lớn hơn 0!")
                return
            
            decrypted = self.cipher.decrypt(text, key)
            
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, decrypted)
            
            self.status_label.config(text=f"Đã giải mã thành công! Độ dài: {len(decrypted)}")
            
        except ValueError as e:
            messagebox.showerror("Lỗi", f"Khoá không hợp lệ: {e}")
            self.status_label.config(text="Lỗi giải mã")
    
    def clear_text(self):
        """Xoá tất cả"""
        self.text_entry.delete(0, tk.END)
        self.key_entry.delete(0, tk.END)
        self.result_text.delete(1.0, tk.END)
        self.status_label.config(text="Sẵn sàng")

# Chạy ứng dụng
if __name__ == "__main__":
    root = tk.Tk()
    app = TranspositionUI(root)
    root.mainloop()