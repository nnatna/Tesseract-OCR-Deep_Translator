import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pytesseract
from PIL import Image, ImageTk
from deep_translator import GoogleTranslator


def browse_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")]
    )
    if file_path:
        path_entry.config(state='normal')
        path_entry.delete(0, tk.END)
        path_entry.insert(0, file_path)
        path_entry.config(state='readonly')

        try:
            img = Image.open(file_path)
            img.thumbnail((250, 250))
            img_tk = ImageTk.PhotoImage(img)
            review_image.config(image=img_tk, text="")
            review_image.image = img_tk
        except Exception as e:
            messagebox.showerror("Image Error", f"Could not load image: {e}")

def extract_text():
    file_path = path_entry.get()
    if file_path:
        try:
            img = Image.open(file_path)
            CONFIG = r'-l khm+eng --oem 3 --psm 6'
            text = pytesseract.image_to_string(img, config=CONFIG)
            text_output.delete(1.0, tk.END)
            text_output.insert(1.0, text)
        except Exception as e:
            messagebox.showerror("OCR Error", f"Failed to extract text. Make sure Tesseract is installed and configured.\n\nError: {e}")
    else:
        messagebox.showwarning("Input Required", "Please browse and select an image file first.")

def clear_text():
    text_output.delete(1.0, tk.END)
    translation_output.delete(1.0, tk.END)

def save_text():
    content = text_output.get(1.0, "end-1c")
    if not content.strip():
        messagebox.showwarning("Save Warning", "The text area is empty. Nothing to save.")
        return
 
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(content)
            messagebox.showinfo("Success", "File saved successfully!")
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save the file: {e}")
def copy_text():
    content = text_output.get(1.0, "end-1c")
    if content.strip():
        root.clipboard_clear()
        root.clipboard_append(content)
        alert_copy.config(text="Copied extracted text to clipboard!", fg="green")
        root.after(2000, lambda: alert_copy.config(text=""))
    else:
        messagebox.showwarning("Copy Warning", "There is no text to copy.")


def copy_translation_text():
    content = translation_output.get(1.0, "end-1c")
    if content.strip():
        root.clipboard_clear()
        root.clipboard_append(content)
        alert_copy.config(text="Copied translation to clipboard!", fg="green")
        root.after(2000, lambda: alert_copy.config(text=""))
    else:
        messagebox.showwarning("Copy Warning", "There is no translated text to copy.")


def save_translation_text():
    content = translation_output.get(1.0, "end-1c")
    if not content.strip():
        messagebox.showwarning("Save Warning", "The translation area is empty. Nothing to save.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(content)
            messagebox.showinfo("Success", "Translated text saved successfully!")
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save the translation: {e}")


def translate_text(event=None):
    target_lang_name = combo.get()
    source_text = text_output.get(1.0, "end-1c").strip()
    
    if not source_text:
        if event is None:
            messagebox.showwarning("Translation Warning", "Please extract text from an image first.")
        return
    
    if target_lang_name == "Select...":
        if event is None:
            messagebox.showwarning("Translation Warning", "Please select a target language.")
        return

    lang_map = {"English": "en", "Khmer": "km", "Chinese": "zh-CN",
                 "French": "fr", "German": "de", "Spanish": "es",
                 "Japanese": "ja", "Korean": "ko", "Russian": "ru", "Arabic": "ar"}
    target_code = lang_map.get(target_lang_name)

    if not target_code:
        if event is None:
            messagebox.showwarning("Translation Warning", "Selected language is not supported.")
        return

    try:
        translated = GoogleTranslator(source='auto', target=target_code).translate(source_text)
        translation_output.delete(1.0, tk.END)
        translation_output.insert(1.0, translated)
    except Exception as e:
        messagebox.showerror("Translation Error", f"Failed to translate text: {e}")

root = tk.Tk()
root.title("Grid File Browser")
root.geometry("600x700")
root.config(padx=20, pady=20)

root.columnconfigure(1, weight=1)


header_label = tk.Label(root, text="Tesseract-OCR & Translation", bg="lightgray", fg="black", font=("Arial", 16, "bold"))
header_label.grid(row=0, column=0, columnspan=3, padx=10, pady=20, sticky="ew")


tk.Label(root, text="File Path:").grid(row=1, column=0, padx=10, pady=20, sticky="w")

path_entry = tk.Entry(root, state='readonly')
path_entry.grid(row=1, column=1, padx=5, pady=10, sticky="ew")

browse_btn = tk.Button(root, text="Browse...", command=browse_file)
browse_btn.grid(row=1, column=2, padx=5, pady=10)

#frame for buttons
frame1 = tk.Frame(root,
                   bg="lightgray",
                   )
frame1.grid(row=2, column=0, columnspan=3, padx=5, pady=10, sticky="ew")
btn_extract = tk.Button(frame1,
                         text="Extract Text",
                         command=extract_text
                         )
btn_extract.grid(row=0, column=0, padx=10, pady=10)

btn_save = tk.Button(frame1,
                      text="Save Text",
                      command=save_text
                      )
btn_save.grid(row=0, column=1, padx=10, pady=10)

btn_copy = tk.Button(frame1,
                      text="Copy text",
                      command=copy_text
                      )
btn_copy.grid(row=0, column=2, padx=10, pady=10)

btn_clear = tk.Button(frame1, text="Clear",
                       command=clear_text
                       )
btn_clear.grid(row=0, column=3, padx=10, pady=10)

#frame for output
frame2 = tk.Frame(root,
                   bg="white",
                   height=300)
frame2.grid(row=3, column=0, columnspan=3, padx=5, pady=10, sticky="ew")
frame2.columnconfigure(1, weight=1)

review_image = tk.Label(frame2, text="Image preview will appear here", bg="white")
review_image.grid(row=0, column=0, padx=10, pady=10, sticky="nw")

text_output = tk.Text(frame2, height=10)
text_output.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

alert_copy = tk.Label(root, text="", fg="green")
alert_copy.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

#Frame for Translation
frame3 = tk.Frame(root,
                   bg="lightgray",
                   height=100)
frame3.grid(row=5, column=0, columnspan=3, padx=5, pady=10, sticky="ew")
frame3.columnconfigure(1, weight=1)

frame_translate = tk.Frame(frame3, bg="lightgray")
frame_translate.grid(row=0, column=0, columnspan=3, padx=10, pady=10, sticky="ew")
options = ["Khmer", "English", "Chinese", "French", "German", "Spanish", "Japanese", "Korean", "Russian", "Arabic"]

tk.Label(frame_translate, text="Choose an option:").grid(row=0, column=0, padx=10, pady=20)

combo = ttk.Combobox(frame_translate, values=options, state="readonly")
combo.grid(row=0, column=1, padx=10, pady=20)
combo.set("Select...")
combo.bind("<<ComboboxSelected>>", translate_text)

btn_translate = tk.Button(frame_translate, text="Translate", command=translate_text)
btn_translate.grid(row=0, column=2, padx=10, pady=10)

btn_save1 = tk.Button(frame_translate, text="Save Text", command=save_translation_text)
btn_save1.grid(row=0, column=3, padx=10, pady=10)

btn_copy1 = tk.Button(frame_translate, text="Copy Text", command=copy_translation_text)
btn_copy1.grid(row=0, column=4, padx=10, pady=10)

btn_clear1 = tk.Button(frame_translate, text="Clear Text", command=clear_text)
btn_clear1.grid(row=0, column=5, padx=10, pady=10)

tk.Label(frame3, text="Translation:").grid(row=1, column=0, padx=10, pady=10, sticky="w")


translation_output = tk.Text(frame3, height=5)
translation_output.grid(row=1, column=1,  padx=10, pady=10, sticky="ew")


root.mainloop()