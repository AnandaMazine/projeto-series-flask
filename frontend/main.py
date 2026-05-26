import os

import flet as ft
import requests

API_URL = os.getenv("API_URL", "http://127.0.0.1:5000/series")

def main(page: ft.Page):
    page.title = "Catálogo de Séries"
    page.bgcolor = "#F9FAFB"
    page.padding = 40
    page.scroll = "adaptive"

    COR_TERRACOTA = "#C2410C"
    COR_VERDE_MUSGO = "#3F6212"
    COR_TEXTO_ESCURO = "#1F2937"
    COR_TEXTO_MUTED = "#6B7280"

    header = ft.Column(
        [
            ft.Text("Catálogo de Séries", size=40, weight=ft.FontWeight.BOLD, color=COR_TEXTO_ESCURO),
            ft.Text("Seu catálogo pessoal de histórias e maratonas.", size=16, color=COR_TEXTO_MUTED),
            ft.Divider(color="#E5E7EB", height=30),
        ],
        spacing=5
    )

    nome = ft.TextField(
        label="Nome da Série", 
        border_color="#D1D5DB", 
        color=COR_TEXTO_ESCURO,
        label_style=ft.TextStyle(color=COR_TEXTO_MUTED),
        focused_border_color=COR_TERRACOTA
    )
    genero = ft.TextField(
        label="Gênero", 
        border_color="#D1D5DB", 
        color=COR_TEXTO_ESCURO,
        label_style=ft.TextStyle(color=COR_TEXTO_MUTED),
        focused_border_color=COR_TERRACOTA
    )
    nota = ft.TextField(
        label="Nota (Ex: 9.5)", 
        border_color="#D1D5DB", 
        color=COR_TEXTO_ESCURO,
        label_style=ft.TextStyle(color=COR_TEXTO_MUTED),
        focused_border_color=COR_TERRACOTA
    )
    
    feedback = ft.Text("", weight=ft.FontWeight.W_500)

    lista_series = ft.Column(spacing=12, scroll="auto", expand=True)

    def criar_card_serie(nome_serie, genero_serie, nota_serie):
        return ft.Container(
            content=ft.Row(
                [
                    ft.Column(
                        [
                            ft.Text(nome_serie, size=18, weight=ft.FontWeight.BOLD, color=COR_TEXTO_ESCURO),
                            ft.Text(genero_serie, size=14, color=COR_TEXTO_MUTED),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=2,
                        expand=True
                    ),
                    ft.Container(
                        content=ft.Text(f"⭐ {nota_serie}", size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                        bgcolor=COR_VERDE_MUSGO,
                        padding=ft.Padding(left=12, top=6, right=12, bottom=6),
                        border_radius=20
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            bgcolor=ft.Colors.WHITE,
            padding=15,
            border_radius=10,
            shadow=ft.BoxShadow(
                blur_radius=4,
                color="#0A000000",
                offset=ft.Offset(0, 2)
            )
        )

    def carregar_series(e=None):
        try:
            lista_series.controls.clear()
            feedback.value = ""
            response = requests.get(API_URL, timeout=5)
            
            if response.status_code == 200:
                dados = response.json()
                for serie in dados:
                    card = criar_card_serie(serie['nome'], serie['genero'], serie['nota'])
                    lista_series.controls.append(card)
                feedback.value = ""
            else:
                feedback.value = f"Não foi possível carregar as séries: {response.status_code}."
                feedback.color = ft.Colors.RED_600
        except Exception as exc:
            feedback.value = f"Erro ao conectar com a API: {exc}"
            feedback.color = ft.Colors.RED_600
        
        page.update()

    def adicionar_serie(e):
        if not nome.value or not genero.value or not nota.value:
            feedback.value = "Por favor, preencha todos os campos."
            feedback.color = ft.Colors.RED_600
            page.update()
            return

        try:
            dados = {
                "nome": nome.value,
                "genero": genero.value,
                "nota": float(nota.value)
            }

            response = requests.post(API_URL, json=dados, timeout=5)

            if response.status_code == 201:
                feedback.value = f"'{nome.value}' cadastrada com sucesso!"
                feedback.color = COR_VERDE_MUSGO
                nome.value = ""
                genero.value = ""
                nota.value = ""
                carregar_series()
            else:
                feedback.value = "Erro ao cadastrar a série na API."
                feedback.color = ft.Colors.RED_600
        except ValueError:
            feedback.value = "A nota deve ser um número válido (ex: 9.5)."
            feedback.color = ft.Colors.RED_600
        except Exception as exc:
            feedback.value = f"Falha na conexão com o servidor: {exc}"
            feedback.color = ft.Colors.RED_600

        page.update()

    btn_add = ft.Button(
        content=ft.Text("Adicionar Série"),
        icon=ft.Icons.ADD,
        style=ft.ButtonStyle(
            color=ft.Colors.WHITE,
            bgcolor=COR_TERRACOTA, 
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
        on_click=adicionar_serie,
        height=45
    )

    painel_cadastro = ft.Container(
        content=ft.Column(
            [
                ft.Text("Nova Série", size=22, weight=ft.FontWeight.W_600, color=COR_TEXTO_ESCURO),
                nome,
                genero,
                nota,
                btn_add,
                feedback
            ],
            spacing=18
        ),
        bgcolor=ft.Colors.WHITE,
        padding=25,
        border_radius=12,
        expand=1
    )

    painel_lista = ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text("Séries Cadastradas", size=22, weight=ft.FontWeight.W_600, color=COR_TEXTO_ESCURO),
                        ft.IconButton(
                            icon=ft.Icons.REFRESH, 
                            icon_color=COR_TERRACOTA, 
                            tooltip="Atualizar Lista",
                            on_click=carregar_series
                        )
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                ft.Divider(color="#E5E7EB"),
                lista_series
            ]
        ),
        bgcolor=page.bgcolor,
        expand=2
    )

    layout_dashboard = ft.Row(
        controls=[painel_cadastro, painel_lista],
        alignment=ft.MainAxisAlignment.START,
        vertical_alignment=ft.CrossAxisAlignment.START,
        spacing=35,
        expand=True
    )

    page.add(header, layout_dashboard)
    
    carregar_series()

ft.run(main, view=ft.AppView.WEB_BROWSER)