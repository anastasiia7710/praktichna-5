# praktichna-5
# Практична робота №4
### ТЕМА: Python модуль tkinter. Графічні об’єкти (віджети) та їх властивості.
### МЕТА: навчитися створювати графічні об’єкти за допомогою модуля tkinter
#### Завдання_1. Створити проект «Анкета»
```javascript
from tkinter import *
from tkinter import messagebox

BG = "salmon"

def show():
    global photo
    # Файл 11.gif має знаходитися в одній папці з програмою
    try:
        photo = PhotoImage(file="11.gif")
        label6.configure(image=photo)
    except TclError:
        messagebox.showerror("Помилка", "Файл 11.gif не знайдено в папці з програмою")

def inf():
    s = edit4.get()
    if s == "111M":
        messagebox.showinfo("Про спеціальність", s + "\nСпеціальність 111 Математика\n"
                            "Освітня програма Комп’ютерна математика")
    elif s == "COM":
        messagebox.showinfo("Про спеціальність", s + "\nСпеціальність 014 Середня освіта\n"
                            "Освітня програма Середня освіта. Математика, інформатика")
    else:
        messagebox.showinfo("Про спеціальність", s + "\nТакої спеціальності на факультеті немає")

# 1. Головне вікно
root = Tk()
# 2. Заголовок
root.title("Анкета")
# 3. Розміри та положення
root.geometry("300x550+500+100")
# 4. Колір вікна
root["bg"] = BG

# 5. Прізвище
label1 = Label(root, text="Прізвище:", bg=BG)
label1.pack()
# 6.
edit1 = Entry(root, width=25)
edit1.pack()

# 7. Ім'я
label2 = Label(root, text="Ім'я:", bg=BG)
label2.pack()
edit2 = Entry(root, width=25)
edit2.pack()

# 8. По батькові
label3 = Label(root, text="По батькові:", bg=BG)
label3.pack()
edit3 = Entry(root, width=25)
edit3.pack()

# 9-10. Прапорці
checkbutton1 = Checkbutton(root, text="ч", bg=BG, activebackground=BG)
checkbutton1.pack()
checkbutton2 = Checkbutton(root, text="ж", bg=BG, activebackground=BG)
checkbutton2.pack()

# 11. Мітка
label4 = Label(root, text="Виберіть курс:", bg=BG)
label4.pack()

# 12. Перемикачі
result1 = IntVar()
result1.set(1)
Radiobutton1 = Radiobutton(root, text=1, variable=result1, value=1, bg=BG, activebackground=BG).pack()
Radiobutton2 = Radiobutton(root, text=2, variable=result1, value=2, bg=BG, activebackground=BG).pack()
Radiobutton3 = Radiobutton(root, text=3, variable=result1, value=3, bg=BG, activebackground=BG).pack()
Radiobutton4 = Radiobutton(root, text=4, variable=result1, value=4, bg=BG, activebackground=BG).pack()

# 13. Спеціальність
label5 = Label(root, text="Спеціальність", bg=BG)
label5.pack()
edit4 = Entry(root, width=25)
edit4.pack()

# 14. Кнопка «Про спеціальність»
button1 = Button(root, text="Про спеціальність", width=20, command=inf)
button1.pack()

# 15. Мітка для фото
label6 = Label(root, bg=BG)
label6.pack()

# 16. Кнопка «Фото»
button2 = Button(root, text="Фото", width=20, command=show)
button2.pack()

root.mainloop()
```
```javascript
from tkinter import *
from tkinter import messagebox

BG = "salmon"
FONT = ("Verdana", 10)


def show():
    global photo
    # Файл 11.gif має знаходитися в одній папці з програмою
    try:
        photo = PhotoImage(file="11.gif")
        label6.configure(image=photo)
    except TclError:
        messagebox.showerror("Помилка", "Файл 11.gif не знайдено в папці з програмою")


def inf():
    s = edit4.get()
    if s == "111M":
        messagebox.showinfo("Про спеціальність", s + "\nСпеціальність 111 Математика\n"
                            "Освітня програма Комп’ютерна математика")
    elif s == "COM":
        messagebox.showinfo("Про спеціальність", s + "\nСпеціальність 014 Середня освіта\n"
                            "Освітня програма Середня освіта. Математика, інформатика")
    else:
        messagebox.showinfo("Про спеціальність", s + "\nТакої спеціальності на факультеті немає")


root = Tk()
root.title("Анкета")
root.geometry("600x560+500+100")
root.resizable(False, False)
root["bg"] = BG

# Прізвище, ім'я, по батькові
label1 = Label(root, text="Прізвище:", bg=BG, font=FONT)
label1.grid(row=0, column=0, padx=10, pady=12, sticky=E)
edit1 = Entry(root, width=25)
edit1.grid(row=0, column=1, padx=10, pady=12)

label2 = Label(root, text="Ім'я:", bg=BG, font=FONT)
label2.grid(row=1, column=0, padx=10, pady=12, sticky=E)
edit2 = Entry(root, width=25)
edit2.grid(row=1, column=1, padx=10, pady=12)

label3 = Label(root, text="По-батькові:", bg=BG, font=FONT)
label3.grid(row=2, column=0, padx=10, pady=12, sticky=E)
edit3 = Entry(root, width=25)
edit3.grid(row=2, column=1, padx=10, pady=12)

# Стать
checkbutton1 = Checkbutton(root, text="ч", bg=BG, activebackground=BG, font=FONT)
checkbutton1.grid(row=3, column=1, sticky=W, padx=10)
checkbutton2 = Checkbutton(root, text="ж", bg=BG, activebackground=BG, font=FONT)
checkbutton2.grid(row=4, column=1, sticky=W, padx=10)

# Курс
label4 = Label(root, text="Виберіть курс:", bg=BG, font=FONT)
label4.grid(row=5, column=0, rowspan=4, padx=10, sticky=E)

result1 = IntVar()
result1.set(1)
for i in range(1, 5):
    Radiobutton(root, text=i, variable=result1, value=i, bg=BG,
                activebackground=BG, font=FONT).grid(row=4 + i, column=1, sticky=W, padx=10)

# Спеціальність
label5 = Label(root, text="Назва спеціальності:", bg=BG, font=FONT)
label5.grid(row=9, column=0, padx=10, pady=12, sticky=E)
edit4 = Entry(root, width=25)
edit4.grid(row=9, column=1, padx=10, pady=12)

button1 = Button(root, text="Про спеціальність", width=20, command=inf)
button1.grid(row=10, column=1, pady=8)

# Фото
label6 = Label(root, bg=BG)
label6.grid(row=0, column=2, rowspan=5, padx=10, pady=10)

button2 = Button(root, text="Фото", width=20, command=show)
button2.grid(row=11, column=1, pady=8)

root.mainloop()
```
