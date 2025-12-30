import tkinter as tk 
def convert():
    inches = float(entry.get())
    cm = inches * 2.54
    result_label.config(text=f"{cm} cm")
root = tk.Tk()
root.geometry("400x400")
root.title("Lenght Converter App")
tk.Label(root, text="Enter inches:").pack(pady=10)
entry = tk.Entry(root)
entry.pack(pady=5)
tk.Button(root, text="Convert", command=convert).pack(pady=10)
result_label = tk.Label(root, text="Result:")
result_label.pack(pady=10)
root.mainloop()