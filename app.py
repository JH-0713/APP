import asyncio
from optparse import TitledHelpFormatter
from tkinter.constants import CENTER
from tkinter.font import ITALIC

import flet as fl
from flet import ThemeMode, Text, TextField, OutlinedButton, Column, CrossAxisAlignment, Container, Colors, FontWeight, \
    ElevatedButton, FilledButton, FilledTonalButton, View, Image, Size, Icon, control, Alignment, Row

from flet.controls.material.icons import Icons


def main(page: fl.Page):
    # configurações
    page.title = "EcoNova"
    page.theme_mode = ThemeMode.DARK  # ThemeMode.LIGHT ou DARK
    page.window.width = 400
    page.window.height = 700

    # Funções

    # Navegar
    def navigation(route):
        asyncio.create_task(
            page.push_route(route)
        )

    # Gerenciar as telas(routes)
    def route_change():
        page.views.clear()
        page.views.append(
            View(
                route="/",
                spacing=35,
                controls=[
                    fl.AppBar(
                        leading=Icon(icon=Icons.ECO_OUTLINED, color=Colors.GREEN_500),
                        leading_width=50,
                        title=Text(text_titulo.value, color=Colors.BLUE_600, size=22),
                        title_spacing=10,
                        toolbar_height=45,
                        actions=[
                            fl.PopupMenuButton(
                                items=[
                                    fl.PopupMenuItem(" Pagina Inicial"),
                                    fl.PopupMenuItem(" Locais de Reciclagem"),
                                    fl.PopupMenuItem(" Sites com Ideias"),
                                ],
                            ),
                        ],
                    ),

                    Container(
                        Column(

                            controls=[

                                Text("Qual Material Deseja Reciclar Hoje?",
                                    size=25

                                     ),


                            ],
                            alignment=fl.Alignment.CENTER,
                            horizontal_alignment = fl.CrossAxisAlignment,

                        ),

                    ),

                ],

                width=400,
            )
        )
        if page.route == "/locais_reci":
            page.views.append(
                View(
                    route="/locais_reci",
                    controls=[
                        fl.AppBar(
                        ),

                    ]
                )
            )

    # Voltar

    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            top_view = page.views[-1]

    # Componentes
    text_titulo = Text("EcoNova")
    # Eventos
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()


fl.run(main)
