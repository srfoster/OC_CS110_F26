def run_code():
    # This is meant to teach users how WMDs can harm people and how they can be stopped.
    with open("Story1.txt", "w") as f:
        f.write("Welcome! \n You are a recent college graduate looking for a job.\n"
                "You have applied to many companies but have\n"
                "not heard back about your applications.\n"
                "You call the companies to ask about them, but all they say is\n"
                "that you have been denied. You ask why, but they only tell you\n"
                "that an algorithm made the decision.")
    with open("Story2.txt", "w") as f:
        f.write("As you walk home from the company's building, you start to wonder\n"
                "why they couldn't tell you what about your application led the\n"
                "algorithm to reject you. You wonder how many others have been\n"
                "denied by the algorithm. You make it your life's mission to\n"
                "investigate this occurrence.")
    with open("Story3.txt", "w") as f:
        f.write("You have been investigating the algorithms companies use in their hiring processes.\n"
                "You discover that thousands of people have been denied jobs because of them.\n"
                "You try to find others who have experienced these algorithms.\n"
                "However, you learn that many people are struggling to survive because of the lack of jobs.\n"
                "Many have starved or become homeless as a result.\n")
    with open("Story4.txt", "w") as f:
        f.write("You begin to wonder how else algorithms have harmed people's lives.\n"
                "Through your research, you discover that Big Johnny Co. has created thousands of algorithms and sold them to other companies and businesses.\n"
                "As a result, not only have hiring processes been affected, but so have other systems, such as healthcare and education.\n"
                "\n"
                "You worry about the future because of what you have seen these algorithms do to people in hiring.\n"
                "What have they done to people in the other systems they affect?\n")
    with open("Story5.txt", "w") as f:
        f.write("You are now viewing the story of one of the many people who have suffered because of these algorithms.\n"
                "\n"
                "George is a middle-aged man who has just been laid off from his job at Company X.\n"
                "He was very good at his job and made many improvements that made the underlying code more efficient.\n"
                "However, the algorithm determined that his work was poor and that he was slacking off, so George was laid off.\n"
                "Even though everyone knew George was a top-of-the-line engineer, the CEO trusted the algorithm and let him go.\n"
                "George is now struggling to find a new job because this algorithm is used everywhere.\n"
                "He has lost everything: his job, his house, and his wife. He couldn't support his family, so they left him.\n"
                "George is now homeless and can't find a job because the algorithm has deemed him unqualified.\n"
                "\n"
                "The end")
    with open("Story5_Continued.txt", "w") as f:
        f.write("The end? \n"
                ".........\n"
                "\n"
                ".........\n")
    with open("Story5_Continued2.txt", "w") as f:
        f.write("What? \n"
                "What happened? \n"
                "I was just viewing the story of George? \n"
                "Is this a glitch? \n"
                ".........\n"
                ".........\n")
    with open("Story5_Continued3.txt", "w") as f:
        f.write(
                "ENTERING STAGE 2...."
                "\n"
                "\n"
                "\n"
                "\n"
                "........"
        )
    with open("Story5_Continued4.txt", "w") as f:
        f.write(
                "You have been given a chance to intervene in George's story.\n"
                "Do you accept the challenge?\n"
                "Yes or no?\n"
                )
    with open("Story5_Redemption.txt", "w") as f:
        f.write("You take over the body of the head advisor at Big Johnny Co.\n"
                "Your word carries significant influence over the direction of the algorithm because of a favor you did for the CEO.\n"
                "\n"
                "???\n"
                "You really want to know the backstory of the body you've taken over?\n"
                "......\n"
                "Sigh...\n"
                "\n"
                "REALLY????\n"
                "Okay, okay, fine.\n"
                "\n"
                "The body you've taken over belongs to someone named Jimmy.\n"
                "The CEO, Johnny, has been your sworn brother ever since you did him a favor.\n"
                "As such, your word carries a lot of weight with the company's Board of Directors.\n"
                "You've essentially become the head of the board.\n"
                "Because of this, you can basically do anything.\n"
                "\n"
                "There, there's your backstory.\n"
                ".......\n"
                "What do you mean you want to know what the favor was?\n"
                "Don't worry about it. -_-\n"
                "NAH\n"
                )
    with open("Story5_RedemptionP2.txt", "w") as f:
        f.write("Okay, moving on.\n"
                "You are now tasked with figuring out how to change the algorithm to prevent people from being harmed.\n"
                "You will be given choices to help you reach a solution. You can go back if you reach a dead end or a bad ending.\n"
                "\n"
                "May the odds be in your favor.")
    with open("Interactive_Story5.txt", "w") as f:
        f.write("You are now with the Board of Directors, discussing what changes need to be made to the algorithms.\n"
                "CONTEXT:\n"
                "Some directors are worried about inaccurate results being provided to companies because their families and friends are being affected, too.\n"
                "However, Bogard and his lackeys are driven by money and would rather not change anything.\n"
                "\n"
                "RESTRICTIONS AND INFORMATION:\n"
                "You cannot remove Bogard or his lackeys.\n"
                "However, Bogard's lackeys are easily influenced.\n"
                "Johnny may be the CEO, but a two-thirds majority vote is needed to approve a proposal.\n"
                "There are 15 members of this board, including the CEO, whose vote counts as two.\n"
                "Bogard's group includes seven members."
                "\n"
                "\n"
                "OPTIONS:\n"
                "A. You pressure Bogard's lackeys into voting in your favor.\n"
                "B. You try to find a compromise that solves the problem and profits the company.\n"
                "C. You play dirty.\n"
                "D. You try to reason with Bogard.\n"
            
                )
    # What happens if you choose an option:
    #Option A is wrong
    with open("Interactive_Choice_A_OPT1.txt", "w") as f:
        f.write("You tried to pressure Bogard's lackeys. However, you learn the hard way that they are so firmly under his influence that only he can sway them.\n"
                "Bogard finds out about your attempt and decides to oust Johnny and you from the company with a majority vote.\n")
    #Option B is right
    with open("Interactive_Choice_B_OPT2.txt", "w") as f:
        f.write("You talk to your fellow directors and propose a plan to change the algorithms while also making them more appealing to companies.\n"
                "\n"
                "What is the plan? Pick:\n"
                "A. Propose revamping the algorithm using feedback and providing a guide or video explaining how it reaches its answers. Then, show companies how its accuracy has improved and how it could lead to better results. \n This could make the new algorithm more appealing to companies, which may pay an upgrade fee. You could also offer additional upgrades and improvements later to generate ongoing revenue.\n"
                "B. Simplify the algorithm by removing some of its checks so it can process applications faster, then sell the faster version to companies before collecting enough feedback to evaluate its results.\n"
                "C. Change the algorithm to prioritize the criteria each company says are most important, even if those criteria do not improve the overall accuracy of its decisions.\n"
                "D. Change the algorithm to learn from each company's past decisions so its results match that company's preferences, without first checking whether those past decisions were fair or accurate.\n"
                )
    #Option C
    with open("Interactive_Choice_C_OPT3.txt", "w") as f:
        f.write("You decide to blackmail Bogard.\n"
                "\n"
                "What do you use to blackmail him? Pick:\n"
                "A. You discover his tax fraud and threaten to expose him.\n"
                "B. You create an AI-generated voice recording of Bogard making racist and sexist comments about the workers.\n"
        )
    with open("Interactive_Choice_C_OPT3_CONTINUED_A.txt", "w") as f:
        f.write("You threaten to expose Bogard for tax fraud, but he calls your bluff.\n"
                "You lose your cool and expose him anyway.\n"
                "\n"
                "RESULT:\n"
                "Apparently, you forgot that Bogard handles all the company's finances as CFO, and the company ends up under investigation.\n"
                "The algorithms now have to be sold at a fraction of their original price to cover legal fees and fines.\n"
                "More companies now have the algorithms, which leads to more damage.")
    with open("Interactive_Choice_C_OPT3_CONTINUED_B.txt", "w") as f:
        f.write("You decided to inconspiciously use one of the IT employees email to email everyone in the company the voice memo \n"
                "\n"
                "RESULT: \n"
                "Some of the employees that dont know Bogard are furious, however, anyone who actually knows Bogard, knows he only driven by money \n"
                "He doesnt care who you are as long as you can make money \n"
                "The company investigates and catches you \n"
                "You now stand trial for deflamation and end up in jail \n"
                "GAME OVER!"
        )
    #option D
    with open("Interactice_Choice_D_OPT4.txt", "w") as f:
        f.write("You decide to reason with Bogard\n"
                "\n"
                "RESULT: \n"
                "You explain that people are getting hurt because of the algorithms, but Bogard says its too expensive to change them and companies dont seem to be complaining \n"
                "... \n"
                "Its impossible to reason with someone that only has greed in his eyes"
                )
    
    import tkinter as tk
    from tkinter import ttk


    window = tk.Tk()
    window.title("WMD Scenario")
    window.geometry("1000x700")
    window.minsize(820, 600)

    style = ttk.Style(window)
    style.configure("Main.TFrame", background="#F2F4F7")
    style.configure("Card.TFrame", background="#FFFFFF")
    style.configure("Choice.TButton", font=("Segoe UI", 12), padding=(12, 8))

    main = ttk.Frame(window, style="Main.TFrame", padding=24)
    main.pack(fill="both", expand=True)

    menu_footer = ttk.Frame(main, style="Main.TFrame")
    menu_footer.pack(side="bottom", fill="x", pady=(8, 0))
    ttk.Button(
        menu_footer,
        text="Return to main menu",
        command=window.destroy,
        style="Choice.TButton",
    ).pack(fill="x", padx=6, pady=5)

    actions = ttk.Frame(main, style="Main.TFrame")
    actions.pack(side="bottom", fill="x", pady=(16, 0))

    card = ttk.Frame(main, style="Card.TFrame", padding=16)
    card.pack(fill="both", expand=True)

    story_text = tk.Text(
        card,
        wrap="word",
        font=("Segoe UI", 14),
        background="#FFFFFF",
        foreground="#263238",
        padx=16,
        pady=12,
        relief="flat",
        highlightthickness=0,
    )
    story_text.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(card, command=story_text.yview)
    scrollbar.pack(side="right", fill="y")
    story_text.configure(yscrollcommand=scrollbar.set)


    def show(title, text, buttons=()):
        window.title(title)
        story_text.configure(state="normal")
        story_text.delete("1.0", "end")
        story_text.insert("1.0", text.strip())
        story_text.configure(state="disabled")
        story_text.yview_moveto(0)

        for button in actions.winfo_children():
            button.destroy()

        for button_text, callback in buttons:
            ttk.Button(
                actions,
                text=button_text,
                command=callback,
                style="Choice.TButton",
            ).pack(fill="x", padx=6, pady=5)

    def read_story(filename):
        with open(filename, "r") as f:
            return f.read()


    story = read_story("Story1.txt")
    story2 = read_story("Story2.txt")
    story3 = read_story("Story3.txt")


    def button_next():
        show(
            "WMD Scenario Part 2", story2, [("Next", button_next2)]
        )


    def button_next2():
        show(
            "WMD Scenario Part 3", story3, [("Next", button_next3)]
        )


    def button_next3():
        show(
            "WMD Scenario Part 4",
            read_story("Story4.txt"),
            [("Next", button_next4)],
        )


    def button_next4():
        show(
            "WMD Scenario Part 5",
            read_story("Story5.txt"),
            [("Next", button_next5)],
        )


    def button_next5():
        show(
            "The end?",
            read_story("Story5_Continued.txt"),
            [("Next", button_next6)],
        )


    def button_next6():
        show(
            "???",
            read_story("Story5_Continued2.txt"),
            [("Next", button_next7)],
        )


    def button_next7():
        show(
            "Stage 2",
            read_story("Story5_Continued3.txt"),
            [("Next", button_next8)],
        )


    def button_next8():
        show(
            "Stage 2",
            read_story("Story5_Continued4.txt"),
            [("yes", button_next9), ("no", button_next9_p2)],
        )


    def button_next9():
        text = (
            "You have accepted the challenge.\n"
            "You can now intervene in George's story.\n"
            "Your decisions will affect the outcome.\n"
            "Good luck!\n"
        )
        show(
            "Stage 2", text, [("Next", button_next10)]
        )


    def button_next9_p2():
        text = (
            "What? You thought you could just say no?\n"
            "LOL, you have no choice but to say yes.\n"
            "You have been given a chance to intervene in George's story.\n"
            "Do you accept the challenge?\n"
            "Yes or no?\n"
        )
        show(
            "Stage 2",
            text,
            [("yes", button_next9), ("no", button_next9_p2)],
        )


    def button_next10():
        show(
            "Stage 2 Continued",
            read_story("Story5_Redemption.txt"),
            [("Next", button_next11)],
        )
    def button_next11():
        show(
            "Stage 2 Continued",
            read_story("Story5_RedemptionP2.txt"),
            [("Next", button_next12)],
        )
    def button_next12():
        show(
            "Stage 2: Interactive",
            read_story("Interactive_Story5.txt"),
            [
                ("Choice A", interactive1_optA),
                ("Choice B", interactive1_optB),
                ("Choice C", interactive1_optC),
                ("Choice D", interactive1_optD),
            ],
        )


    def interactive1_optA():
        show(
            "Choice A",
            "You chose to pressure Bogard's lackeys into voting in your favor.\n\n"
            + read_story("Interactive_Choice_A_OPT1.txt"),
            [("Back to choices", button_next12)],
        )


    def interactive1_optB():
        show(
            "Choice B",
            "You chose to find a compromise that solves the problem and profits the company."
            + read_story("Interactive_Choice_B_OPT2.txt"),
            [   ("Option A", button_next13),
                ("Option B", button_nextB2),
                ("Option C", button_nextB3),
                ("Option D", button_nextB4),
                ("Back to choices", button_next12)],
        )


    def button_nextB2():
        show(
            "Option B",
            "You simplify the algorithm and rush an incomplete version to market.\n\n"
            "RESULT:\n"
            "Without enough testing or feedback, inaccurate decisions spread faster "
            "and fewer safeguards are in place. This harms more people.",
            [("Back to choices", interactive1_optB)],
        )


    def button_nextB3():
        show(
            "Option C",
            "You change the algorithm to follow each company's stated criteria.\n\n"
            "RESULT:\n"
            "The algorithm becomes more biased when company criteria reflect unfair "
            "or inaccurate preferences.",
            [("Back to choices", interactive1_optB)],
        )


    def button_nextB4():
        show(
            "Option D",
            "You teach the algorithm to copy each company's past decisions.\n\n"
            "RESULT:\n"
            "Past discrimination becomes a pattern for future decisions. The "
            "algorithm repeats unfair outcomes instead of correcting them.",
            [("Back to choices", interactive1_optB)],
        )


    def interactive1_optC():
        show(
            "Choice C",
            "You chose to play dirty." + read_story("Interactive_Choice_C_OPT3.txt"),
            [
                ("Option A", button_next12C1),
                ("Option B", button_next12C2),
                ("Back to choices", button_next12)],
        )

    def button_next12C1():
        show(
            "Choice A",
            read_story("Interactive_Choice_C_OPT3_CONTINUED_A.txt"),
            [("Back to choices", button_next12)]

        )
    def button_next12C2():
        show(
            "Choice B",
            read_story("Interactive_Choice_C_OPT3_CONTINUED_B.txt"),
            [("Back to choices", button_next12)]
        
        )
    def interactive1_optD():
        show(
            "Choice D",
            read_story("Interactice_Choice_D_OPT4.txt"),
            [("Back to choices", button_next12)],
        )
    #story continued
    def button_next13():
        show(
            "Successful Plan",
            "You propose improving the algorithm with feedback, explanations, and "
            "regular accuracy checks. Companies receive clearer guidance about how "
            "decisions are made, and upgrades can be sold when improvements are proven.\n\n"
            "RESULT:\n"
            "The plan protects people from unfair decisions while giving the company "
            "a responsible way to earn revenue.",
            [("Next", button_next14)],
        )
    def button_next14():
        show(
            "Conclusion",
            "Because of your choices, the algorithms sold by Big Johhny Co. "
            "stopped hurting people lives, and made it more fair and clear. "
            "People are now given reasons why they were rejected or treated a certain way. "
            "\n"
            "George and the people of the world are now able to find jobs that are suited to them!"
            " Congrats!",
        )


    show("WMD Scenario", story, [("Next", button_next)])
    window.mainloop()
