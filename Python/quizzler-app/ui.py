from tkinter import *

THEME_COLOR = "#375362"
class QuizInterface:
    def __init__(self):
        self.window=Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)
        self.score_label=Label(text="Score : 0", fg="white", bg=THEME_COLOR, font=("Arial", 15, 'bold'))
        self.score_label.grid(row=0, column=1)
        self.canvas=Canvas(width=300, height=250, bg='white')
        self.question_text=self.canvas.create_text(150, 125,text="Blah blah blah", fill="black", font=("Arial",20,'italic'))
        self.canvas.grid(row=1, column=0, columnspan=2, pady=20)
        true_button=PhotoImage(file='images/true.png')
        false_button=PhotoImage(file='images/false.png')
        self.true_button=Button(image=true_button)
        self.true_button.grid(row=2, column=0, pady=20)
        self.false_button=Button(image=false_button)
        self.false_button.grid(row=2, column=1, pady=20)
        self.canvas.create_image
        self.window.mainloop()
