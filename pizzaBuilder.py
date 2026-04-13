import flet as ft

def main(page: ft.Page):
    def appear(e):
        image.visible = cheeseButton.value
        image2.visible = hamButton.value
        image3.visible = pineButton.value

    page.window.resizable = False
    page.window.width = 510
    page.window.height = 750

    
    #Container = ft.Container(height=500, width=500, bgcolor=ft.Colors.PURPLE_100, on_click=countMiss)
    hamButton = ft.Switch(data=0, label="Ham", on_change=appear)
    cheeseButton = ft.Switch(data=0, label="Cheese", on_change=appear)
    pineButton = ft.Switch(data=0, label="Pineapple", on_change=appear)
    background = ft.Image(src="images/pizza.png")
    image = ft.Image(src="images/cheese.png", visible=False, left=120, top=50, height=300, width=300)
    image2 = ft.Image(src="images/ham.png", visible=False, left=120, top=50)
    image3 = ft.Image(src="images/piña.png", visible=False, left=120, top=50)
    stack = ft.Stack(height=500, width=500, controls=[background, image,image2, image3])

    page.add(stack, hamButton, cheeseButton, pineButton)
ft.run(main=main,assets_dir="assets")