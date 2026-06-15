import flet as ft
from models import Cat, Robot
import time


def main(page: ft.Page):
    page.title = "Тамагочи"
    page.window_width = 400
    page.window_height = 650
    page.bgcolor = "white"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    my_pet = Cat("Айко")

    # текстовые поля
    name_txt = ft.Text(f"Имя: {my_pet.name}", size=24, weight=ft.FontWeight.BOLD)
    type_txt = ft.Text(f"Тип: {my_pet.type}", size=18, color="blue")
    hunger_txt = ft.Text(f"Голод: {my_pet.hunger}/100", size=18, color="red")
    happy_txt = ft.Text(f"Счастье: {my_pet.happiness}/100", size=18, color="green")
    msg_txt = ft.Text("жми!", size=16, italic=True, color="grey")

    path_cat = "idle.gif"
    path_robot = "robot.gif"

    # картинка питомца
    pet_img = ft.Image(src=path_cat, width=200, height=200)

    def update_screen():
        # обновляю все текстовые поля
        name_txt.value = f"Имя: {my_pet.name}"
        type_txt.value = f"Тип: {my_pet.type}"
        hunger_txt.value = f"Голод: {my_pet.hunger}/100"
        happy_txt.value = f"Счастье: {my_pet.happiness}/100"
        page.update()

    def feed_btn_clicked(e):
        # покормить питомца
        my_pet.feed()
        msg_txt.value = "покормил!"
        update_screen()

    def play_btn_clicked(e):
        # поиграть
        my_pet.change_happiness(15)
        my_pet.change_hunger(10)
        # тут можно было бы добавить звук
        msg_txt.value = my_pet.make_sound()
        update_screen()

    def switch_cat(e):
        nonlocal my_pet
        my_pet = Cat("Айко")
        pet_img.src = path_cat
        msg_txt.value = "взял кота!"
        update_screen()

    def switch_robot(e):
        nonlocal my_pet
        my_pet = Robot("Робо")
        pet_img.src = path_robot
        msg_txt.value = "взял робота!"
        update_screen()

    # кнопки - покормить и играть
    btn_feed = ft.Button(
        content=ft.Text("Покормить", color="black"),
        on_click=feed_btn_clicked,
        width=250,
        bgcolor="green_300",
    )

    btn_play = ft.Button(
        content=ft.Text("Играть", color="black"),
        on_click=play_btn_clicked,
        width=250,
        bgcolor="blue_300",
    )

    # кнопки переключения питомцев
    btn_switch_cat = ft.Button(
        content=ft.Text("Кот", color="black"),
        on_click=switch_cat,
        width=120,
        bgcolor="orange_200",
    )

    btn_switch_robot = ft.Button(
        content=ft.Text("Робот", color="black"),
        on_click=switch_robot,
        width=120,
        bgcolor="grey_300",
    )

    # собираю всё вместе
    main_column = ft.Column([
        name_txt,
        type_txt,
        hunger_txt,
        happy_txt,
        pet_img,
        msg_txt,
        ft.Container(height=15),
        btn_feed,
        btn_play,
        ft.Container(height=15),
        ft.Text("выбери:", size=14, color="grey"),
        ft.Row([btn_switch_cat, btn_switch_robot], alignment=ft.MainAxisAlignment.CENTER),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8)

    page.add(main_column)


if __name__ == "__main__":
    ft.app(target=main)