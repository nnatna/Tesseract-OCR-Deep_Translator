import tkinter as tk
from tkinter import filedialog
import pytesseract
from PIL import Image, ImageTk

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
            img.thumbnail((250, 250))  # Resize to fit the preview area
            img_tk = ImageTk.PhotoImage(img)
            review_image.config(image=img_tk, text="")  # Set image and clear text
            review_image.image = img_tk  # Keep a reference to prevent garbage collection
        except Exception as e:
            print(f"Error loading image: {e}")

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
            print(f"Error extracting text: {e}")

def clear_text():
    text_output.delete(1.0, tk.END)

def save_text():
    content = text_output.get(1.0, tk.END)
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

def copy_text():
    text_output.clipboard_clear()
    text_output.clipboard_append(text_output.get(1.0, tk.END))
    alert_copy.config(text="Copied to clipboard!", fg="green")
    root.after(2000, lambda: alert_copy.config(text=""))

root = tk.Tk()
root.title("Grid File Browser")
root.geometry("600x600")
root.config(padx=20, pady=20)

root.columnconfigure(1, weight=1)


header_label = tk.Label(root, text="Tesseract-OCR", font=("Arial", 16, "bold"))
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

#frame for image preview and text output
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

tk.Label(frame3, text="Translation:").grid(row=0, column=0, padx=10, pady=10, sticky="w")

translation_output = tk.Text(frame3, height=5)
translation_output.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

root.mainloop()