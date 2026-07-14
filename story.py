from prompt_toolkit.shortcuts import radiolist_dialog, yes_no_dialog
from prompt_toolkit.application import Application
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout
from prompt_toolkit.layout.containers import HSplit, Window
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.widgets import Frame, Button, Label
from prompt_toolkit.styles import Style

def show_story_screen():
    """Экран с текстом-описанием и кнопками."""
    # Текст описания

    story_text = (
        "Вы находитесь в аквапарке и передвами ленивая река.\n"
        "Вам необходимо выбрать надувную игрушку на которой вы бы хотели отправиться в путь.\n"
        "Перед вами лежат: \n"
        "1. надувная лодка в виде дракона\n"
        "2. надувной плот-тигр\n"
        "3. большой надувной дакон\n"
        "Какую из этих игрушек вы бы готели осмотреть?"
    )

    # Переменная для результата
    result = {"choice": None}

    # Создаём кнопки
    btn_raft = Button("Лодка в виде дракона", handler=lambda: set_choice("raft"))
    btn_plot_tiger = Button("Плот-тигр", handler=lambda: set_choice("plot_tiger"))
    btn_dragon = Button("Надувной дракон", handler=lambda: set_choice("dragon"))

    # Функция-обработчик, которая сохраняет выбор и завершает приложение
    def set_choice(value):
        result["choice"] = value
        app.exit()

    # Собираем компоновку: текст сверху, кнопки снизу
    content = HSplit([
        Label(text=story_text),          # текст
        Window(height=1),                # пустая строка для отступа
        HSplit([                         # кнопки в ряд
            btn_raft,
            btn_plot_tiger,
            btn_dragon,
        ], padding=1),
    ])

    # Оборачиваем в рамку
    frame = Frame(content, title="Описание")

    # Создаём приложение
    app = Application(
        layout=Layout(frame),
        full_screen=True,
    )

    # Запускаем
    app.run()

    return result["choice"]