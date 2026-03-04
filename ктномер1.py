balance = 10000
pin = 1331
attempts = 3

while attempts != 0:
    pin_code = int(input('Введите свой пин-код: '))
    if pin_code == pin:
        pin_code = int(input('Введите сумму которую хотите снять:'))
        
        while True:
            print("\nГлавное меню:")
            print("1 – Проверить баланс")
            print("2 – Снять деньги")
            print("3 – Внести деньги")
            print("4 – Выход")
            
            choice = input("Выберите действие (1-4): ")
            
            if choice == '1':
                print(f"Текущий баланс: {balance} руб.")
                
            elif choice == '2':
                s = int(input("Введите сумму, которую хотите снять: "))
                if s <= 0:
                    print("Сумма должна быть больше нуля.")
                elif s > balance:
                    print("Недостаточно средств на счете.")
                else:
                    balance -= s
                    print(f"Вы сняли {s} руб. \nОстаток: {balance} руб.")
            elif choice == '3':
                s = int(input("Введите сумму, которую хотите внести: "))
                if s <= 0:
                    print("Сумма должна быть больше нуля.")
                else:
                    balance += s
                    print(f"Вы внесли {s} руб. баланс обновлён: {balance} руб.")
                    
            elif choice == '4':
                print("Спасибо за использование банкомата! \nДо свидания.")
                exit()
                
            
            else:
                print("Неверный выбор.\nПожалуйста, выберите от 1 до 4.")
    else:
        attempts -= 1
        print('пароль неверный.\nПопробуйте еще раз.')
        print(f'Осталось попыток - {attempts}')

        
else:
    print('попытки закончились.\nКарта заблокирована')



