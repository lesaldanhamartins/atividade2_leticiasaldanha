import tkinter as tk
from tkinter import ttk
from supabase import create_client

URL_SUPABASE = "https://wdkxaesmysusnyfzdoib.supabase.co"
CHAVE_SUPABASE = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Indka3hhZXNteXN1c255Znpkb2liIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODU1Njg1NTksImV4cCI6MjEwMTE0NDU1OX0.DBKTWEVL1ykv3emTuGpwO-IYM3eR5brgzvR7FtDHFiM"

supabase = create_client(URL_SUPABASE, CHAVE_SUPABASE)


def carregar_dados(filtro=""):
    # limpa tabela antes de carregar
    tabela.delete(*tabela.get_children())

    consulta = supabase.table("vendas").select("*")

    # filtro pelo produto
    if filtro:
        consulta = consulta.ilike("produto", f"%{filtro}%")

    resposta = consulta.execute()

    for venda in resposta.data:
        tabela.insert(
            "",
            "end",
            values=(
                venda["id"],
                venda["nome"],
                venda["produto"],
                venda["quantidade"],
                venda["valor_unitario"],
                venda["categoria"],
                venda["data_solicitacao"]
            )
        )


janela = tk.Tk()
janela.title("Consulta de Orçamentos — Supabase")
janela.geometry("900x450")


# Área superior
topo = tk.Frame(janela)
topo.pack(fill="x", padx=10, pady=10)


campo_busca = tk.Entry(topo, width=30)
campo_busca.pack(side="left", padx=(0, 8))


btn_buscar = tk.Button(
    topo,
    text="Consultar",
    command=lambda: carregar_dados(campo_busca.get())
)
btn_buscar.pack(side="left", padx=(0, 8))


btn_atualizar = tk.Button(
    topo,
    text="Atualizar lista",
    command=lambda: carregar_dados()
)
btn_atualizar.pack(side="left")


# Colunas da tabela
colunas = (
    "id",
    "nome",
    "produto",
    "quantidade",
    "valor_unitario",
    "categoria",
    "data_solicitacao"
)


tabela = ttk.Treeview(
    janela,
    columns=colunas,
    show="headings"
)


for coluna in colunas:
    tabela.heading(
        coluna,
        text=coluna.replace("_", " ").capitalize()
    )

    tabela.column(
        coluna,
        width=120
    )


tabela.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=(0, 10)
)


carregar_dados()

janela.mainloop()