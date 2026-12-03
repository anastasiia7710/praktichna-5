from tkinter import *
from tkinter import messagebox

BG = "salmon"


# 17. Обробник кнопки «Фото»
def show():
    global photo
    # Файл 11.gif має знаходитися в одній папці з програмою
    try:
        photo = PhotoImage(file="11.gif")
        label6.configure(image=photo)
    except TclError:
        messagebox.showerror("Помилка", "Файл 11.gif не знайдено в папці з програмою")


# 18. Обробник кнопки «Про спеціальність»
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
