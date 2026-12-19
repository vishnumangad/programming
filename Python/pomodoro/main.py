from tkinter import *
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
window=Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)
timer_text=Label(text='Timer',font=(FONT_NAME, 36, 'bold'), fg=GREEN, bg=YELLOW)
timer_text.grid(column=2, row=1)
canvas=Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
pic=PhotoImage(file='tomato.png')
canvas.create_image(100, 112, image=pic)
canvas.create_text(100, 130, text="00:00", fill='white', font=(FONT_NAME, 34, 'bold'))
canvas.grid(column=2, row=2)
start_button=Button(text="Start", bg=YELLOW)
start_button.grid(column=1, row=3)
reset_button=Button(text="Reset",bg=YELLOW)
reset_button.grid(column=3, row=3)
check_label=Label(text="✔", fg=GREEN, bg=YELLOW)
check_label.grid(column=2, row=4)
window.mainloop()