import random

# Функция 1: Проверка надежности пароля
def check_password(password):
    has_length = False
    has_digit = False
    has_upper = False
    
    if len(password) >= 8:
        has_length = True

    for char in password:
        if char.isdigit():
            has_digit = True
        if char.isupper():
            has_upper = True
            
    if has_length and has_digit and has_upper:
        return "Надежный пароль!"
    elif has_length and (has_digit or has_upper):
        return "Средний пароль. Добавьте цифры и заглавные буквы."
    else:
        return "Слабый пароль! Минимум 8 символов, цифры и заглавные буквы."


# Функция 2: Генератор случайного пароля
def generate_password(length):
    symbols = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%&*"
    new_password = ""

    for i in range(length):
        char = random.choice(symbols)
        new_password += char
        
    return new_password


# Главный цикл программы
while True:
    print("\n=== МЕНЕДЖЕР И АНАЛИЗАТОР ПАРОЛЕЙ ===")
    print("1. Проверить свой пароль")
    print("2. Сгенерировать новый пароль и сохранить")
    print("3. Посмотреть сохраненные пароли")
    print("4. Выход")
    
    choice = input("Выберите действие (1-4): ")
    
    if choice == "1":
        user_pass = input("Введите пароль для проверки: ")
        result = check_password(user_pass)
        print(f"Результат проверки: {result}")
        
    elif choice == "2":
        try:
            site = input("Для какого сервиса/сайта пароль: ")
            length = int(input("Введите желаемую длину пароля (например, 12): "))
            
            if length < 4:
                print("Слишком короткий пароль! Введите длину от 4 символов.")
            else:
                password = generate_password(length)
                print(f"Сгенерирован пароль для {site}: {password}")
                
                with open("passwords.txt", "a", encoding="utf-8") as file:
                    file.write(f"Сервис: {site} | Пароль: {password}\n")
                print("Пароль успешно сохранен в файл passwords.txt!")
                
        except ValueError:
            print("Ошибка: длину пароля нужно вводить цифрами!")
            
    elif choice == "3":
        try:
            with open("passwords.txt", "r", encoding="utf-8") as file:
                print("\n--- СОХРАНЕННЫЕ ПАРОЛИ ---")
                print(file.read())
        except FileNotFoundError:
            print("Сохраненных паролей пока нет!")
            
    elif choice == "4":
        print("Работа завершена. До встречи!")
        break
        
    else:
        print("Неверная команда, выберите 1, 2, 3 или 4.")
