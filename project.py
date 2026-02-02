print("Hello World")

name = input("May I know your name: ")
print(f"Hi {name}! How can I help you today?")

while True:
    md = input("How is your mood? (good / bad / okay): ").lower()

    if md == "good":
        print("Happy to know that! 😊")
        topic = input("Do you want to talk about hobbies or studies? ").lower()

        if topic == "hobbies":
            print("Nice! Hobbies make life fun.")
        elif topic == "studies":
            print("Great! Keep working hard, success will follow.")
        else:
            print("That sounds interesting!")

    elif md == "bad":
        print("Sorry to hear that 😔")
        reason = input("Do you want to share what’s bothering you? (yes / no): ").lower()

        if reason == "yes":
            print("Thank you for sharing. I hope things get better soon.")
        else:
            print("That’s okay. I’m here if you need to talk.")

    elif md == "okay":
        print("That’s alright. Hope your day gets even better! 🙂😊")

    else:
        print("Sorry, I couldn’t understand your mood.")

    choice = input("Do you want to continue chatting? (yes / no): ").lower()
    if choice != "yes":
        print(f"It was nice meeting you, {name}!")
        print(f"Goodbye {name}! 👋")
        break
