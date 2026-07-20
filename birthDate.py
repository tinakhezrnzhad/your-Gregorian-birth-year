import tkinter as tk
from tkinter import messagebox as msg 

def birthDate():
    birth_year = int(birthyearEntry.get().strip())
    birth_month = int(birthmonthEntry.get().strip())
    if birth_month<=9:
        miladi=birth_year+621
        msg.showinfo(title="نتیجه" , message=f"تاریخ تولد شما به میلادی {miladi}")
    elif birth_month>9 :
        miladi=birth_year+622
        msg.showinfo(title="نتیجه" , message=f"تاریخ تولد شما به میلادی {miladi}")

win = tk.Tk()
win.title("تاریخ تولد شما به میلادی ")
win.geometry("500x300")

tk.Label(win , text=" سال تولد به شمسی ").grid(row = 0 , column=1)
birthyearEntry = tk.Entry(win)
birthyearEntry.grid(row=0 , column=0 , padx=5, pady=5)

tk.Label(win , text=" ماه تولد به شمسی ").grid(row=1, column=1)
birthmonthEntry = tk.Entry(win)
birthmonthEntry.grid(row=1 , column=0 , padx=5, pady=5)

labelResult = tk.Label(win , text="")
labelResult.grid(row=2 , column=0 , padx=5 , pady=5)

btn = tk.Button(win , text="بررسی کردن تاریخ تولد شما به میلادی " ,command=birthDate)
btn.grid(row=3 , column=0 , padx=5 , pady=5)

win.mainloop()