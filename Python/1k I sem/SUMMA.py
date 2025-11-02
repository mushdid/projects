import tkinter as tk

root = tk.Tk()

def summa():
    first = int(entry1.get())
    second = int(entry2.get())
    sus = first + second
    label3.config(text=f"Результат: {sus}")

frame = tk.Frame(root)
frame.pack(expand=True)

root.title("Сумма чисел")
root.geometry("200x190")
root.resizable(False, False)

label1 = tk.Label(root, text="Первое число")
label1.place(x = 55, y = 0)

entry1 = tk.Entry(root)
entry1.place(x = 35, y = 20)

plus = tk.Label(root, text="+")
plus.place(x = 90, y = 40)

label2 = tk.Label(root, text="Второе число")
label2.place(x = 55, y = 60)

entry2 = tk.Entry(root)
entry2.place(x = 35, y = 80)

button1 = tk.Button(root, text="Вычислить", command=summa)
button1.place(x = 60, y = 120)

label3 = tk.Label(root, text=f"Результат")
label3.place(x = 60, y = 160)

root.mainloop()