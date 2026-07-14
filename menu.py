from prompt_toolkit import prompt
from prompt_toolkit.shortcuts import radiolist_dialog, yes_no_dialog
from prompt_toolkit.formatted_text import HTML
from prompt_toolkit.shortcuts import radiolist_dialog, yes_no_dialog
from story import show_story_screen

def main():
    result = radiolist_dialog(
        title="Главное меню",
        text="Выберите действие:",
        values=[
            ("start", "Начать игру"),
            ("settings", "Настройки"),
            ("exit", "Выход"),
        ],
    ).run()

    if result == "start":
        choice = show_story_screen()
        if choice == "left":
            print("Вы пошли к реке. Игра продолжается...")
        elif choice == "right":
            print("Вы пошли к горам. Игра продолжается...")
        elif choice == "back":
            print("Возврат в меню.")
            main()  # или просто перезапуск
        # можно добавить другие варианты
    elif result == "settings":
        print("Настройки")
    elif result == "exit":
        if yes_no_dialog(title="Выход", text="Вы уверены?").run():
            print("До свидания!")
    else:
        print("Отмена")

if __name__ == "__main__":
    main()