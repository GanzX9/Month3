import flet as ft
from datetime import datetime


def main(page: ft.Page):
    page.title = "Мое первое приложение!"
    page.theme_mode = "light"

    text_hello = ft.Text("Hello world")

    greeting_history = []
    history_text = ft.Text("История приветствий:")

    name_input = ft.TextField(
        label="Введите имя",
        expand=True,
    )

    def on_button_click(e):
        user_name = name_input.value.strip()

        if not user_name:
            text_hello.value = "Введите корректное имя!"
            text_hello.color = "red"
            page.update()
            return

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = f"{now} - Привет, {user_name}!"

        text_hello.value = f"Hello {user_name}"
        text_hello.color = None

        greeting_history.append(record)

        history_text.value = (
            "История приветствий:\n" +
            "\n".join(greeting_history)
        )

        name_input.value = ""
        page.update()

    def theme_change(e):
        page.theme_mode = (
            "dark"
            if page.theme_mode == "light"
            else "light"
        )
        page.update()

    def clear_history(e):
        greeting_history.clear()
        history_text.value = "История приветствий:"
        page.update()

    send_button = ft.ElevatedButton(
        "Отправить",
        on_click=on_button_click
    )

    theme_button = ft.ElevatedButton(
        "Сменить тему",
        on_click=theme_change
    )

    clear_button = ft.ElevatedButton(
        "Очистить историю",
        on_click=clear_history
    )

    buttons = ft.Row([
        name_input,
        send_button,
        theme_button,
        clear_button
    ])

    page.add(
        text_hello,
        buttons,
        history_text
    )


ft.app(target=main)
