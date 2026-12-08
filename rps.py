import random

user_score = 0
computer_score = 0
while True:

    options = ["камень", "ножницы", "бумага"]
    computer_choice = random.choice(options)

    print("Игра: Камень, Ножницы, Бумага!")
    user_choice = input("Введите свой выбор (камень/ножницы/бумага): ")
    user_choice = user_choice.lower()
    print(f"Компьютер выбрал: {computer_choice}")

    if user_choice == computer_choice:
        print("Ничья!")
    elif user_choice  == "Камень" and computer_choice == "Ножницы":
        print("Ты победи!")
        user_score += 1
    elif user_choice == "Ножницы" and computer_choice == "Бумага":
        print("Ты победил!")
        user_score += 1
    elif user_choice == "Бумага"  and computer_choice == "Камень":
        print("Ты победил!")
        user_score += 1
    else:
        print("Победил комьпютер!")
        computer_score += 1

    print(f"\nСчетЖ Ты {user_score} - {computer_score} Комьютер")
    
    play_again = input("\nХочешь сыграть еше? (yes/on): ")
    if play_again.lower() != "Yes":
        print("Спасибо за игру!")
        break


  