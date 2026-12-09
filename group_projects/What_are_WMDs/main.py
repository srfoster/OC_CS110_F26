#This will integrate everyone's modules.
while True:
    print("=" * 65)
    print("Welcome to the Weapons of Math Destruction Interactive Module!")
    print("=" * 65)
    print("\nChoose a topic:\n")
    print("1. Opacity")
    print("2. Scale")
    print("3. Damaging")
    print("4. Interactive Story")
    print("5. Test Your Knowledge\n")

    choice = input("Enter a number from 1 to 5: ")
    
    print("")
    # change template file name to your file
    if choice == "1":
        from sylvester_opacity_module import run_code
        run_code()
    elif choice == "2":
        import alex_scale_module
        alex_scale_module.run_scale_module()
    elif choice == "3":
        from ryan_henricks_damaging import run_code
        run_code()
    elif choice == "4":
        from Evan_text_Story import run_code
    elif choice == "5":
        import Keiichi_Furui_Quizes
        Keiichi_Furui_Quizes.run_quiz()
    else:
        print("Invalid choice.\n")
