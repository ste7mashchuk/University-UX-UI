"""Практична робота №1. Варіант 25: конвертер енергії (Дж - кал - кВт·год)."""
import math

# Скільки джоулів в одній одиниці
UNITS = {
    "1": ("Дж", 1.0),
    "2": ("кал", 4.184),
    "3": ("кВт·год", 3_600_000.0),
}

LINE = "=" * 46


def show_menu(title, items, back="Назад"):
    """Виводить меню і повертає коректний вибір користувача."""
    valid = [str(i) for i in range(1, len(items) + 1)] + ["0"]
    while True:
        print(f"\n{LINE}\n  {title}\n{LINE}")
        for number, item in enumerate(items, 1):
            print(f"  {number}. {item}")
        print(f"  0. {back}")
        print("-" * 46)
        choice = input(f"Введіть число від 0 до {len(items)}: ").strip()
        if choice in valid:
            return choice
        print(f"Помилка: пункту «{choice}» немає в меню.")


def input_value(unit):
    """Запитує невід'ємне число, доки його не буде введено правильно."""
    while True:
        text = input(f"Значення в {unit}: ").strip().replace(",", ".")
        try:
            value = float(text)
        except ValueError:
            print("Помилка: потрібно ввести число, наприклад 12.5")
            continue
        if not math.isfinite(value):
            print("Помилка: число має бути скінченним.")
        elif value < 0:
            print("Помилка: енергія не може бути від'ємною.")
        elif value > 1e300:
            print("Помилка: занадто велике число (максимум 1e300).")
        else:
            return value


def convert(value, source, target):
    """Переводить значення з однієї одиниці в іншу через джоулі."""
    return value * UNITS[source][1] / UNITS[target][1]


def fmt(number):
    return f"{number:.10g}"


def ask_repeat():
    while True:
        answer = input("\n1 - ще одне значення, 0 - назад: ").strip()
        if answer in ("0", "1"):
            return answer == "1"
        print("Помилка: введіть 1 або 0.")


def conversion_menu():
    """Меню вибору напрямку: з якої одиниці переводити."""
    names = [name for name, _ in UNITS.values()]
    while True:
        source = show_menu("КОНВЕРТАЦІЯ: з якої одиниці?", names)
        if source == "0":
            return
        targets = [key for key in UNITS if key != source]
        choice = show_menu(
            f"З {UNITS[source][0]} у яку одиницю?",
            [UNITS[key][0] for key in targets],
        )
        if choice == "0":
            continue
        target = targets[int(choice) - 1]
        while True:
            value = input_value(UNITS[source][0])
            result = convert(value, source, target)
            print(f"\n>>> Результат: {fmt(value)} {UNITS[source][0]} = "
                  f"{fmt(result)} {UNITS[target][0]}")
            if not ask_repeat():
                break


def table_menu():
    """Переводить одне значення одразу в усі одиниці."""
    names = [name for name, _ in UNITS.values()]
    while True:
        source = show_menu("УСІ ОДИНИЦІ: у чому задано значення?", names)
        if source == "0":
            return
        while True:
            value = input_value(UNITS[source][0])
            print(f"\n  {'Одиниця':<10}| Значення")
            print("  " + "-" * 10 + "+" + "-" * 20)
            for key, (name, _) in UNITS.items():
                print(f"  {name:<10}| {fmt(convert(value, source, key))}")
            if not ask_repeat():
                break


THEORY = {
    "1": ("Одиниці енергії",
          "Дж - одиниця енергії в SI: 1 Дж = 1 Н·м = 1 Вт·с.\n"
          "кал - теплота для нагрівання 1 г води приблизно на 1 °C.\n"
          "кВт·год - енергія приладу 1 кВт за 1 годину роботи."),
    "2": ("Формули переведення",
          "1 кал = 4.184 Дж (термохімічна калорія)\n"
          "1 кВт·год = 3 600 000 Дж\n"
          "E(Дж) = значення * k;  результат = E(Дж) / k\n"
          "де k - кількість джоулів в одиниці."),
    "3": ("Приклади з життя",
          "Лампа 10 Вт за 100 годин споживає 1 кВт·год.\n"
          "1 ккал на етикетці продукту = 1000 кал = 4184 Дж."),
}


def theory_menu():
    titles = [title for title, _ in THEORY.values()]
    while True:
        choice = show_menu("ТЕОРЕТИЧНІ ВІДОМОСТІ", titles)
        if choice == "0":
            return
        title, text = THEORY[choice]
        print(f"\n--- {title} ---\n{text}")
        input("\nНатисніть Enter, щоб повернутися...")


def about_author():
    print("\n--- Про автора ---")
    print("Автор: [Стельмащук Олександр Іванович]")
    print("Група: ПД-21, ДУІКТ")
    print("Практична робота №1, варіант 25 - конвертер енергії")
    input("\nНатисніть Enter, щоб повернутися...")


def main():
    items = ["Конвертація енергії", "Значення в усіх одиницях",
             "Теоретичні відомості", "Про автора"]
    actions = {"1": conversion_menu, "2": table_menu,
               "3": theory_menu, "4": about_author}
    while True:
        choice = show_menu("КОНВЕРТЕР ЕНЕРГІЇ", items, back="Вихід")
        if choice == "0":
            break
        actions[choice]()
    print("Роботу завершено.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nРоботу завершено.")
