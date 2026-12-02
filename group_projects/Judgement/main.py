
import tkinter as tk  
import jet     
import alexander
import christian
import raily
import joey
import random
import time

easy_list = [alexander.PAE , christian.PCE , raily.PRE_1 , alexander.PAE2, jet.PJE , joey.PJE]
medium_list = [alexander.PAM, raily.PRM_1, raily.PRM_2 , jet.PJM , joey.PJM]
hard_list = [alexander.PAH, raily.PRH_1, raily.PRH_2 , jet.PJH ,joey.PJH]
# added my prompts to the lists JET

selected_difficulty = []

global bonus
bonus = 0       #is for extra information button

global reputation
reputation = 0

def spacer(): #this function is for the introduction spacers specifically JET
    my_spacer = tk.Label(introduction,text="")
    my_spacer.configure(bg= jet.backgroundColor)
    my_spacer.pack()
    return

def spacer2(): #this function is for the decision spacers specifically JET
    my_spacer = tk.Label(decision, text="")
    my_spacer.configure(bg= jet.backgroundColor)
    my_spacer.pack()


def easy_press():
    global selected_difficulty
    selected_difficulty = easy_list.copy()
    global denials_remaining
    denials_remaining = 3
    global time_limit
    time_limit = 45
    introduction.destroy()

def medium_press():
    global selected_difficulty
    selected_difficulty = medium_list.copy()
    global denials_remaining
    denials_remaining = 2
    global time_limit
    time_limit = 30
    introduction.destroy()

def hard_press():
    global selected_difficulty
    selected_difficulty = hard_list.copy()
    global bonus 
    bonus = 1
    global denials_remaining
    denials_remaining = 2
    global time_limit
    time_limit = 20
    introduction.destroy()

introduction = tk.Tk()
introduction.title("Warden's Judgement")
introduction.geometry("800x500")

introduction.configure(bg= jet.backgroundColor) # added a background color for the main window JET

spacer() #cleaned up spacer so it can just be written as a function instead of multiple lines over and over. JET

introduction_title = tk.Label(introduction, text = "Warden's Judgement", font = ("Impact", 30), fg= "red", wraplength=700)
introduction_title.configure(bg= jet.backgroundColor) #added background color to match JET
introduction_title.pack()


introduction_label = tk.Label(introduction, text = "This game will decide the fate of criminals that you will never see. There is limited information available. There may be a right answer, but you may not know until it is too late. Please choose a difficulty level and good luck on your first day of work as the warden\n""\n"
                              "WARNING: Due to budget cuts in the prison, you may have less denials than you expect due to capacity.", font=("Arial", 16), fg= jet.fontColor, wraplength=700) #added font color so you can see it JET
introduction_label.configure(bg= jet.backgroundColor) #added background color to match JET
introduction_label.pack(pady=30)


easy_button = tk.Button(introduction, text="Easy", command=easy_press)
easy_button.pack()

spacer()

medium_button = tk.Button(introduction, text="Medium", command=medium_press)
medium_button.pack()


spacer()

hard_button = tk.Button(introduction, text="Hard", command=hard_press)
hard_button.pack()


introduction.mainloop()
print("Selected difficulty:", selected_difficulty)
print("Number of scenarios:", len(selected_difficulty))
print("Time limit:", time_limit)
#shift counters
approved_count = 0
denied_count = 0

x = 0
while x < 3:
    print("Scenarios before selection:", len(selected_difficulty))
    print("Current x:", x)
    decision = tk.Tk()

    decision_finished = False
    timer_job = None
    deadline = time.monotonic() + time_limit

    print("Scenarios immediately before random selection:", len(selected_difficulty))

    random_index = random.randrange(len(selected_difficulty))    #randomly chooses one of our packed prompt variables

    random_prompt = selected_difficulty.pop(random_index)        #removes the randomly choosen variable to not get duplicates

    prompt, accepted, denied, approved_score, denied_score = random_prompt                    #unpacks the variables back into the 3 parts

    def cancel_timer():
        global timer_job

        if timer_job is not None:
            decision.after_cancel(timer_job)
            timer_job = None


    def approve_press():
        global approved_count, decision_finished

        if decision_finished:
            return

        decision_finished = True
        cancel_timer()

        approved_count += 1
        print("Approved!")
        decision.destroy()

        approved_consequence = tk.Tk()
        approved_consequence.title("After Approval")
        approved_consequence.configure(bg=jet.backgroundColor)
        approved_consequence.geometry("800x400")

        approved_consequence_label = tk.Label(
        approved_consequence,
        text=accepted,
        font=("Arial", 16),
        fg=jet.fontColor,
        wraplength=700,
        bg=jet.backgroundColor
    )
        approved_consequence_label.pack(pady=30)

        continue_button = tk.Button(
        approved_consequence,
        text="Continue",
        command=approved_consequence.destroy
    )
        continue_button.pack()


    def denied_press(automatic=False):
        global denials_remaining, denied_count, decision_finished

        if decision_finished:
            return

        if not automatic and denials_remaining <= 0:
            return

        decision_finished = True
        cancel_timer()

        if denials_remaining > 0:
            denials_remaining -= 1

        denied_count += 1

        if automatic:
            print("Time expired! Automatically denied.")
        else:
            print("Denied!")

        decision.destroy()

        denied_consequence = tk.Tk()
        denied_consequence.title("After Denial")
        denied_consequence.configure(bg=jet.backgroundColor)
        denied_consequence.geometry("800x400")

        denied_consequence_label = tk.Label(
        denied_consequence,
        text=denied,
        font=("Arial", 16),
        fg=jet.fontColor,
        wraplength=700,
        bg=jet.backgroundColor
    )
        denied_consequence_label.pack(pady=30)

        continue_button = tk.Button(
        denied_consequence,
        text="Continue",
        command=denied_consequence.destroy
    )
        continue_button.pack()

    def update_timer():
        global timer_job

        timer_job = None

        if decision_finished:
         return

        remaining = max(0, int(deadline - time.monotonic() + 0.999))

        minutes = remaining // 60
        seconds = remaining % 60

        timer_label.config(
            text=f"TIME REMAINING: {minutes:02d}:{seconds:02d}"
        )

        if remaining <= 0:
            denied_press(automatic=True)
            return

        timer_job = decision.after(200, update_timer)

    def additional_info_press(): #additional info command function

        print("I got here")



    decision.title("Will you allow an early release?")
    decision.geometry("1000x700") 
    decision.configure(bg= jet.backgroundColor) #added background color JET

   
    decision_label = tk.Label(decision, text=prompt, font=("Arial", 14), fg= jet.fontColor, wraplength=700)
    decision_label.configure(bg= jet.backgroundColor)
    decision_label.pack(pady=30)
    
    question_label = tk.Label(decision, text = "Will you allow an early release?", font = ("Arial", 20), fg= jet.fontColor, wraplength=700)
    question_label.configure(bg= jet.backgroundColor)
    question_label.pack()

    timer_label = tk.Label(
    decision,
    text="",
    font=("Arial", 24, "bold"),
    fg="red",
    bg=jet.backgroundColor
    )
    timer_label.pack(pady=15)

    #my_spacer = tk.Label(decision, text="")
    #my_spacer.pack()

    denials_label = tk.Label(decision, text = f"Denials Remaining: {denials_remaining}", font =("Arial",16), fg= jet.fontColor, wraplength=700)
    denials_label.configure(bg= jet.backgroundColor)
    denials_label.pack()

    spacer2()

    approved_button = tk.Button(decision, text="Approved", command=approve_press,)
    approved_button.pack()

    spacer2()

    denied_button = tk.Button(decision, text="Denied", command=denied_press, state=tk.NORMAL if denials_remaining > 0 else tk.DISABLED)
    denied_button.pack()

    spacer2()

    if (bonus == 1):
        hard_additional = tk.Button(decision ,text="I need some additional information",command=additional_info_press)   # jet.addInfo())
        hard_additional.pack() # button for the additional info -- jet
    update_timer()

    decision.mainloop()

    x += 1

#After loop
conclusion = tk.Tk()

conclusion.title("Time to clock out")
conclusion.configure(bg= jet.backgroundColor)
conclusion.geometry("800x500") #taller to fit report

# NEW BLOCK: picks a custom ending message based on your choices
if denials_remaining == 0:
    shift_note = "WARDEN REVIEW: You maxed out your denial budget. Expect a call from the state about prison overcrowding."
elif approved_count == 3:
    shift_note = "WARDEN REVIEW: You approved every single release today. Hopefully your trust in rehabilitation pays off."
else:
    shift_note = "WARDEN REVIEW: You balanced public safety with prison capacity limits."

#NEW ENDINGS will be inserted based on reputation from the added value
if reputation <= 10 and reputation >= -10:
    ending = "==Everything In Balance==\n""You did right and wrong somehow keeping it all balanced.\n""Doing the minimum to keep your job and I respect that."
elif reputation <= -11 and reputation >= -20:
    ending = "==Just Clocking In==\n""You did not make best decisions but it could have been worse I guess.\n""In the future I would recommend striving for better outcomes."
elif reputation <= -21 and reputation >= -50:
    ending = "==You Are Fired==\n""The board has reviewed your decisions and unfortunately you have been relieved of your positon.\n""You will not be getting a reference..."
elif reputation <= -51 and reputation >= -80:
    ending = "==Second-Hand Murderer==\n""With your decisions in your position you have terrorized the outside world.\n""With all of these deaths on your hands you will be sent to prison just like the ones you used to judge."
elif reputation >= 11 and reputation <= 20:
    ending = "==Doing Alright==\n""You are seen as a good warden and well respected by your coworkers.\n""You have more work to do however."
elif reputation >= 21 and reputation <= 50:
    ending = "==Reformer==\n""You are making a difference in your community.\n""The board has been noticing, and you should be excited for your next review."
elif reputation >= 51 and reputation <= 80:
    ending = "==Best To Do It==\n""Public opinion of your work is tremendous!\n""You are benevolent yet strict when you need to be. You are being promoted!"
else:
    ending = "adjust ranges"
    
# NEW BLOCK: builds the multi-line summary text using your variables
summary_text = (
    f"{ending}\n\n"
    f"Cases Reviewed: {x}\n"
    f"Early Releases Approved: {approved_count}\n"
    f"Early Releases Denied: {denied_count}\n"
    f"Denials Remaining in Budget: {denials_remaining}\n\n"
    f"{shift_note}\n"
    "You have made your decisions for the day. At this point, you can only stand by your choices."
)
conclusion_label = tk.Label(conclusion, text=summary_text, font=("Arial", 16), fg= jet.fontColor, wraplength=700)
conclusion_label.configure(bg= jet.backgroundColor)
conclusion_label.pack(pady=30)

conclusion_button = tk.Button(conclusion, text="Exit Game", command=conclusion.destroy)
conclusion_button.pack()

conclusion.mainloop()

#Things we will need to add in main.py:
#1. Agree on vairables to ensure text is pulled properly into main loop.

#Things we individually need to do in our own files:
#1. Most importantly finalize the prompts for each of your prisorners one for each difficulty level, Easy, Medium, and Hard.
#2. Setting unique variables for all prompts, accepted consequences, and denied consequences.
#3. Gonna make a function to have the font and background colors so we're not just piling main up and we can more easily change things to how we want
#4. Add a timer for the game itself and if you run out game over.
#5. Summary page at end.

#Eventually we will want to make the game harder by restricting information about the prisoner or how they were arrested.
#To create, "i need more information", when pressing button, def open new, pull from list. put in destroy to remove 
# #Denying a certain prisoner may result in a prison riot which may result in the death of the warden
#possible weighted sums tied to the accepted or dinied prompts that are hidden until the end
#different endings based on the weighted sums

#different possible endings:
#SECOND-HAND MURDERER- letting out too many individuals that are clearly a public risk
#REFORMER- letting out the right prisoners the start a new life
#JUST CLOCKING IN- doing the bare minimum, not very bad but not very good
#LOCK DOWN- did not allow any prisoners early release


