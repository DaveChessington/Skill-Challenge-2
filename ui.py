import flet as ft
from restaurant import Menu,Food

def main(page: ft.Page):
    page.title="Restaurant Menu"
    page.scroll=ft.ScrollMode.AUTO
    menu=Menu()
    menu_view=ft.ListView(
        expand=True,
        spacing=10,
        padding=10,
        controls=[]
    )
    title=ft.Text("Restaurant Menu", size=30, weight=ft.FontWeight.BOLD)
    for food in menu.get_foods():
        f=ft.Card(
            content=ft.Column(
                controls=[
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.RESTAURANT_MENU),
                        title=ft.Text(food.name),
                        subtitle=ft.Text(
                            f"${food.price:.2f} - {food.category}\nIngredients: {', '.join(food.ingredients)}"
                        ),
                    ),
                ]
            ),
        )
        menu_view.controls.append(f)
    page.add(ft.Column(controls=[title, menu_view]))

if __name__ == "__main__":
    ft.run(main)