import random

def get_computer_choice():
    choices = ['камень', 'ножницы', 'бумага']
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "Ничья!"
    
    win_conditions = {
        'камень': 'ножницы',
        'ножницы': 'бумага',
        'бумага': 'камень'
    }
    
    if win_conditions[user_choice] == computer_choice:
        return "Вы победили!"
    else:
        return "Компьютер победил!"

def play_game():
    print("Добро пожаловать в игру 'Камень, Ножницы, Бумага'!")
    print("Для выхода из игры введите 'выход'\n")
    
    while True:
        user_choice = input("Выберите: камень, ножницы или бумага: ").lower().strip()
        
     
        if user_choice == 'выход':
            print("Спасибо за игру! До свидания!")
            break
        
       
        if user_choice not in ['камень', 'ножницы', 'бумага']:
            print("Неправильный ввод. Выберите: камень, ножницы или бумага.")
            continue
        
        computer_choice = get_computer_choice()
        print(f"Компьютер выбрал: {computer_choice}")
        
        result = determine_winner(user_choice, computer_choice)
        print(result)
        print()  

play_game()
