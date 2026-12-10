import marcus_grib as mg
import dj_peeples as dj
import holden_zack as hz
import tkinter as tk
import random

quiz_over = 0
number = 0
answer_set_1 = ["Very Good", "Good", "Bad", "Absolute Garbage"]
question_number = 0
window = tk.Tk()
window.title("Totally Not Sketchy Hiring Software")
question_label = "How are you today?"
answer_set = []

def end_screen():
    global quiz_over
    for variable in window.winfo_children():
        variable.destroy()
    final_result = mg.main_result() + hz.ultimate_result()
    if final_result > 1:
        verdict = "Not Hired"
    else:
        verdict = "Hired"
    tk.Label(window, text=verdict, font=("Arial", 50)).pack()
    quiz_over = 1

modules = {1:mg.list,
           2: dj.list,
           3: hz.list_of_questions}

def answer_clicked(x):
    modules[numbers[0]](x)
    rotator()

def module_decider():
           global numbers
           list = []
           numbers = []
           for i in range(3):
               numbers.append(i + 1)
           while not list:
                      random.shuffle(numbers)
                      list = modules[numbers[0]]()
                      if list:
                          break
                      numbers.pop(0)
                      if numbers == []:
                        end_screen()
                        break
           if list:
               return list

def rotator():
    global question_number
    global answer_set
    question_number += 1
    question_number_display.config(text=f"Question {question_number}")
    answer_set = module_decider()
    if quiz_over:
        return
    question_label_display.config(text=answer_set[0])
    for i in range(1, 5):
           answers[f"answer_{i}"].config(text=answer_set[i], command=lambda num = i: answer_clicked(num))

question_number_display = tk.Label(window, text="Question 0")
question_number_display.pack()
question_label_display = tk.Label(window, text=question_label)
question_label_display.pack()


answers = {}
for i in range(1, 5):
    answers[f"answer_{i}"] = tk.Button(window, text=answer_set_1[i - 1], command=rotator)
    answers[f"answer_{i}"].pack()

window.mainloop()
