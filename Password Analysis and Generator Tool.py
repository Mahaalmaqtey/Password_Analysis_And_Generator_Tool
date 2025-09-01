
import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import re
import sqlite3
import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from collections import Counter

# إنشاء قاعدة البيانات وتخزين كلمات المرور
conn = sqlite3.connect("passwords.db")
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS passwords (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        password TEXT NOT NULL,
        strength TEXT NOT NULL
    )
''')
conn.commit()

class PasswordToolsApp:
    def _init_(self, root):
        self.root = root
        self.root.title("تحليل وتحسين كلمات المرور")
        self.root.geometry("600x500")

        # واجهة التبويبات
        self.tab_control = ttk.Notebook(self.root)
        self.tab_analyze = ttk.Frame(self.tab_control)
        self.tab_generate = ttk.Frame(self.tab_control)
        self.tab_stats = ttk.Frame(self.tab_control)

        self.tab_control.add(self.tab_analyze, text="تحليل كلمة المرور")
        self.tab_control.add(self.tab_generate, text="إنشاء كلمة مرور")
        self.tab_control.add(self.tab_stats, text="إحصائيات وتحليل")
        self.tab_control.pack(expand=1, fill="both")

        self.init_analyze_tab()
        self.init_generate_tab()
        self.init_stats_tab()

    def init_analyze_tab(self):
        lbl_instruction = tk.Label(self.tab_analyze, text="أدخل كلمة المرور لتحليل قوتها:")
        lbl_instruction.pack(pady=10)

        self.entry_password = tk.Entry(self.tab_analyze, width=30, show="*")
        self.entry_password.pack(pady=5)

        btn_analyze = tk.Button(self.tab_analyze, text="تحليل", command=self.analyze_password)
        btn_analyze.pack(pady=10)

        self.lbl_result = tk.Label(self.tab_analyze, text="")
        self.lbl_result.pack()

    def init_generate_tab(self):
        lbl_instruction = tk.Label(self.tab_generate, text="أدخل الكلمات المفتاحية:")
        lbl_instruction.pack(pady=10)

        self.entry_keywords = tk.Entry(self.tab_generate, width=30)
        self.entry_keywords.pack(pady=5)

        btn_generate = tk.Button(self.tab_generate, text="إنشاء", command=self.generate_password)
        btn_generate.pack(pady=10)

        self.lbl_new_password = tk.Label(self.tab_generate, text="")
        self.lbl_new_password.pack()

    def init_stats_tab(self):
        btn_show_stats = tk.Button(self.tab_stats, text="عرض الإحصائيات", command=self.show_stats)
        btn_show_stats.pack(pady=10)

    def analyze_password(self):
        password = self.entry_password.get()
        length = len(password)

        has_lower = bool(re.search(r'[a-z]', password))
        has_upper = bool(re.search(r'[A-Z]', password))
        has_digit = bool(re.search(r'\d', password))
        has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))

        if length < 8:
            strength = "ضعيفة جدًا"
            color = "red"
        elif has_digit and not has_lower and not has_upper and not has_special:
            strength = "ضعيفة"
            color = "red"
        elif has_lower and not has_digit and not has_upper and not has_special:
            strength = "ضعيفة"
            color = "red"
        elif has_lower and has_digit and not has_upper and not has_special:
            strength = "متوسطة"
            color = "orange"
        elif has_lower and has_upper and has_digit and not has_special:
            strength = "قوية"
            color = "green"
        elif has_lower and has_upper and has_digit and has_special:
            strength = "قوية جدًا"
            color = "darkgreen"
        else:
            strength = "غير معروفة"
            color = "black"

        self.lbl_result.config(text=f"قوة كلمة المرور: {strength}", fg=color)

        # حفظ البيانات في قاعدة البيانات
        cursor.execute("INSERT INTO passwords (password, strength) VALUES (?, ?)", (password, strength))
        conn.commit()

    def generate_password(self):
        keywords = self.entry_keywords.get()
        if not keywords:
            self.lbl_new_password.config(text="أدخل كلمات مفتاحية أولاً!", fg="red")
            return

        random_chars = ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%^&*", k=6))
        new_password = f"{keywords}_{random_chars}"

        self.lbl_new_password.config(text=f"كلمة المرور: {new_password}", fg="blue")

        # حفظ البيانات في قاعدة البيانات
        cursor.execute("INSERT INTO passwords (password, strength) VALUES (?, ?)", (new_password, "غير محددة"))
        conn.commit()

    def show_stats(self):
        cursor.execute("SELECT strength FROM passwords")
        data = [row[0] for row in cursor.fetchall()]

        if not data:
            messagebox.showinfo("إحصائيات", "لا توجد بيانات كافية لتحليلها.")
            return

        counts = Counter(data)
        labels, values = zip(*counts.items())

        plt.figure(figsize=(6, 4))
        plt.bar(labels, values, color=['red', 'orange', 'green', 'darkgreen'])
        plt.xlabel("مستوى القوة")
        plt.ylabel("عدد كلمات المرور")
        plt.title("توزيع قوة كلمات المرور")
        plt.show()

        # تطبيق Clustering باستخدام KMeans
        strength_map = {"ضعيفة جدًا": 0, "ضعيفة": 1, "متوسطة": 2, "قوية": 3, "قوية جدًا": 4}
        numerical_data = [strength_map[strength] for strength in data]

        X = np.array(numerical_data).reshape(-1, 1)
        kmeans = KMeans(n_clusters=3, random_state=0, n_init=10)
        clusters = kmeans.fit_predict(X)

        plt.figure(figsize=(6, 4))
        plt.scatter(range(len(X)), X, c=clusters, cmap='viridis')
        plt.xlabel("كلمة المرور")
        plt.ylabel("مستوى القوة")
        plt.title("تحليل Clustering لقوة كلمات المرور")
        plt.show()

if _name_ == "_main_":
    root = tk.Tk()
    app = PasswordToolsApp(root)
    root.mainloop()

# إغلاق الاتصال بقاعدة البيانات عند انتهاء البرنامج
conn.close()