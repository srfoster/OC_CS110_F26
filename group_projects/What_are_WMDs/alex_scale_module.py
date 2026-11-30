#This module will talk about Scale from Weapons of Math Destruction.

import random

def pause():
    input("Press Enter to continue...")

def user_greeting():
    print("Hello!")
    pause()
    print("This module will talk about Scale from our reading of Weapons of Math Destruction.")
    pause()
    print()
    print("-" * 35)
    print("        The Keyword Screen")
    print("-" * 35)

#Variables
screen_words = 5            # how many keywords are being screened
screen_need = 3             # how many keywords a resume needs to pass the screen

def current_settings():
    print()
    print("Current settings:")
    print(" # of Resumes being screened:            1000")
    print(" # of Keywords being screened:             ", screen_words)
    print(" # of Keywords a resume needs to pass:     ", screen_need)
    print()

def ask_to_run_demo():
    answer = input("Would you like to run the demo? (yes/no): ").strip().lower()
    if answer in ["yes", "y"]:
        print()
        print("Running the demo...")
        return True
    else:
        print("Demo skipped.")
        return False

def count_words():
    # Counts how many of the manager's keywords show up on one resume.
    found = 0
    for i in range(screen_words):
        # keyword shows up 50% of the time, because these applicants describe their experience in different words than the manager's list
        if random.random() < 0.5:
            found = found + 1
    return found

def run_simulation(n):
    # Counters. starts at 0.
    qualified = 0
    screen_reject = 0    # qualified people the keyword screen rejected

    # Go through the applicants one at a time
    for person in range(n):
        skill = random.random()

        # Only look at people who are qualified (skill above 0.5)
        if skill > 0.5:
            qualified = qualified + 1

            # counts keywords on the resume
            if count_words() < screen_need:
                screen_reject = screen_reject + 1

    # results
    print()
    print("Applicants:", n)
    print("Qualified applicants:", qualified)
    print("Qualified applicants wrongly rejected by the keyword screen:", screen_reject)

    # same rule applied to 100,000 applicants
    harm_per_applicant = screen_reject / n
    big = round(harm_per_applicant * 100000)
    print()
    print("If this same screen ran on 100,000 applicants, about", big, "qualified people would be wrongly rejected. An algorithm can apply these settings in seconds. ")
    print("With how fast it can complete this task, it will start affecting more people over time. This is why Scale is an ingredient in Weapons of Math Destruction.")

def play_module():
    # Everything the user sees, from the greeting to the results
    user_greeting()
    print()
    print("The following settings will be used to show how a keyword screen affects more people as it scales.")
    print("Everyone is qualified, but describes their experience in different words compared to the keyword list. If there are no keywords found, the resume is automatically rejected.")
    current_settings()
    pause()
    if ask_to_run_demo():
        run_simulation(1000)

def ask_replay_or_menu():
    # Asks what to do next. Gives back "replay" or "menu".
    print()
    print("That's it. What would you like to do next?")
    print("  1. Replay this module")
    print("  2. Return to main menu")
    choice = input("Type 1 or 2: ").strip()
    while choice != "1" and choice != "2":
        choice = input("Please type 1 or 2: ").strip()
    if choice == "1":
        return "replay"
    return "menu"

def run_scale_module():
    # Keep replaying until the user chooses the main menu
    playing = True
    while playing:
        play_module()
        if ask_replay_or_menu() == "menu":
            playing = False
            print()
            print("Returning to main menu...")
