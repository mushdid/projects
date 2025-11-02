import tkinter as tk

root = tk.Tk()

entry = tk.Entry(root)
button = tk.Button(root, text="Нажми меня", command=lambda: print("Кнопка нажата"))

entry.pack(padx=10, pady=10)
button.pack(padx=10, pady=10)

root.mainloop()