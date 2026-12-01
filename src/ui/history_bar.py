import flet as ft

from .video_card import create_video_card
from modules.files_manager import load_history
import ui

class HistoryTab:
    def __init__(self, page: ft.Page, colors: dict, theme_selected: str):
        self.page = page
        self.colors = colors
        self.theme_selected = theme_selected
        self.info = load_history()

        self.selected_cards = []

        self.tools = ft.Row(
            controls=[
                ft.Button(
                    content=ft.Text(f"Добавить: {len(self.selected_cards)}"),
                    disabled=True
                )
            ]
        )

        self.grid = ft.GridView(
            expand=True,
            runs_count=4,  # Количество столбцов (8)
            #max_extent=50,  # Максимальный размер клетки
            child_aspect_ratio=0.9,  # Клетки квадратные (1:1)
            spacing=0,  # Отступ между клетками (0 для сплошной доски)
            run_spacing=0,  # Отступ между строками (0)
        )
        self.cards_list = ft.ListView(controls=[self.grid])
        self.cards_list_wrapper = ft.ShaderMask(
            expand=True,
            margin=ft.Margin.only(top=30),
            content=self.cards_list,
            blend_mode=ft.BlendMode.DST_IN,
            shader=ft.LinearGradient(
                begin=ft.Alignment.TOP_CENTER,
                end=ft.Alignment.BOTTOM_CENTER,
                colors=[
                    ft.Colors.TRANSPARENT,  # Верхний край прозрачный
                    ft.Colors.BLACK,  # Середина непрозрачная
                    ft.Colors.BLACK,  # Середина непрозрачная
                    ft.Colors.TRANSPARENT,  # Нижний край прозрачный
                ],
                stops=[0.0, 0.05, 0.95, 1.0],  # Настройте проценты под свои нужды
            ),
        )

        self._load_video_info()

    def build(self) -> ft.Stack:
        return ft.Stack(
                    controls=[
                        self.cards_list_wrapper,
                        self.tools
                    ],
                    expand=1,
        )

    def select_cards(self, e):
        card = e.control
        print(card.key)
        if card.border == None:
            self.selected_cards.append(card.key)
            card.border = ft.Border.all(2, self.colors["primary"])
            self.tools.controls[0].disabled = False
        else:
            self.selected_cards.remove(card)
            card.border = None
        if len(self.selected_cards) != 0:
            self.tools.controls[0].disabled = False
        else:
            self.tools.controls[0].disabled = True
        self.tools.controls[0].content.value = f"Выбрано: {len(self.selected_cards)}"
        self.page.update()


    def _load_video_info(self):

        for key, info in list(reversed(self.info.items())):
            card = create_video_card(
                key=key,
                info=info,
                colors=self.colors,
                on_delete=lambda k, c: None,
                btndisabled=True,
                is_horizontal=False,
                on_click=lambda e: self.select_cards(e)
            )
            self.grid.controls.append(card)


        self.page.update()
