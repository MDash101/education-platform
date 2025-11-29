import tkinter as tk
from tkinter import filedialog, messagebox

# إنشاء النافذة الرئيسية
root = tk.Tk()
root.title("مترجم لغة ب.هـ.م")
root.geometry("1000x700")
root.configure(bg="#f5f5f5")

# دالة لمسح المحتوى
def clear_text():
    text_input.delete("1.0", tk.END)
    text_output.delete("1.0", tk.END)

# دالة لحفظ الناتج كملف HTML
def save_as_html():
    html = text_output.get("1.0", tk.END)
    if not html.strip():
        messagebox.showwarning("تحذير", "لا يوجد محتوى لحفظه.")
        return
    file_path = filedialog.asksaveasfilename(defaultextension=".html", filetypes=[("HTML Files", "*.html")])
    if file_path:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html)
        messagebox.showinfo("تم", "تم حفظ الملف بنجاح!")

# دالة مبدئية للترجمة
def translate_bhm():
    bhm_code = text_input.get("1.0", tk.END)
    html_output = f"""<!-- هنا سيكون ناتج الترجمة من ب.هـ.م إلى HTML -->
<!-- المحتوى الأصلي:
{bhm_code}
-->"""
    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, html_output)

# إطار الأزرار
btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(pady=10)

# زر الترجمة
btn_translate = tk.Button(btn_frame, text="📤 ترجمة", command=translate_bhm, width=20, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
btn_translate.pack(side=tk.LEFT, padx=10)

# زر المسح
btn_clear = tk.Button(btn_frame, text="🗑️ مسح الكل", command=clear_text, width=20, bg="#f44336", fg="white", font=("Arial", 12, "bold"))
btn_clear.pack(side=tk.LEFT, padx=10)

# زر الحفظ
btn_save = tk.Button(btn_frame, text="💾 حفظ كـ HTML", command=save_as_html, width=20, bg="#2196F3", fg="white", font=("Arial", 12, "bold"))
btn_save.pack(side=tk.LEFT, padx=10)

# مربع الإدخال
text_input = tk.Text(root, wrap=tk.WORD, height=20, width=60, font=("Arial", 12))
text_input.pack(pady=10, padx=10, side=tk.LEFT, expand=True)

# مربع الإخراج
text_output = tk.Text(root, wrap=tk.WORD, height=20, width=60, font=("Courier New", 12), bg="#f0fff0")
text_output.pack(pady=10, padx=10, side=tk.RIGHT, expand=True)

# بدء التطبيق
root.mainloop()
