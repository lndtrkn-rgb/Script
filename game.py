import random


def play_guess_number():
    secret = random.randint(1, 100)
    tries = 7
    print('--- Угадай число от 1 до 100 ---')
    while tries > 0:
        raw = input('Ваш вариант (или q для выхода): ').strip()
        if raw.lower() == 'q':
            print('Загаданное число было:', secret)
            return
        if not raw.isdigit():
            print('Введите целое число.')
            continue
        guess = int(raw)
        tries -= 1
        if guess < secret:
            print('Больше!')
        elif guess > secret:
            print('Меньше!')
        else:
            print(f'Верно! Это {secret}. Осталось попыток: {tries}')
            return
    print('Попытки закончились. Это было число', secret)


def play_rps():
    choices = ['камень', 'ножницы', 'бумага']
    beats = {'камень': 'ножницы', 'ножницы': 'бумага', 'бумага': 'камень'}
    print('--- Камень, ножницы, бумага ---')
    while True:
        raw = input('Ваш выбор (к/н/б или q): ').strip().lower()
        if raw == 'q':
            return
        player = {'к': 'камень', 'н': 'ножницы', 'б': 'бумага'}.get(raw)
        if player is None:
            print('Введите к, н или б.')
            continue
        computer = random.choice(choices)
        print(f'Вы: {player}. Компьютер: {computer}.')
        if player == computer:
            print('Ничья!')
        elif beats[player] == computer:
            print('Вы победили!')
        else:
            print('Компьютер победил.')


def main():
    print('=== Простые игры ===')
    while True:
        print('1. Угадай число')
        print('2. Камень, ножницы, бумага')
        print('3. Выход')
        choice = input('Выберите: ').strip()
        if choice == '1':
            play_guess_number()
        elif choice == '2':
            play_rps()
        elif choice == '3':
            print('До встречи!')
            break
        else:
            print('Нет такого варианта.')


if __name__ == '__main__':
    main()
