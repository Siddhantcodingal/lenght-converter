
import tkinter as tk

def convert():
    
    inches = float(entry.get())
    cm = inches * 2.54
    
    
    lbl_result.config(text=f"{cm} cm")


root = tk.Tk()
root.title("Inches to CM")
root.geometry("250x150")

entry = tk.Entry(root)
entry.pack(pady=10)


btn = tk.Button(root, text="Convert to CM", command=convert)
btn.pack(pady=5)


lbl_result = tk.Label(root, text="0.0 cm")
lbl_result.pack(pady=10)


root.mainloop()