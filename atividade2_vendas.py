import gradio as gr
from supabase import create_client
import pandas as pd
import datetime

URL_SUPABASE = "https://wdkxaesmysusnyfzdoib.supabase.co"
CHAVE_SUPABASE = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Indka3hhZXNteXN1c255Znpkb2liIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODU1Njg1NTksImV4cCI6MjEwMTE0NDU1OX0.DBKTWEVL1ykv3emTuGpwO-IYM3eR5brgzvR7FtDHFiM"

supabase = create_client(URL_SUPABASE, CHAVE_SUPABASE)  

def cadastrar_cliente(nome, email, telefone, empresa, produto, quantidade, valor_unitario, categoria, observacoes):
    if not nome or not email:
        gr.Warning("Nome e email são obrigatórios!")
        return None

    quantidade = int(quantidade)

    supabase.table("vendas").insert({
        'nome': nome,
        'email': email,
        'telefone': telefone,
        'empresa': empresa,
        'produto': produto,
        'quantidade': quantidade,
        'valor_unitario': valor_unitario,
        'categoria': categoria,
        'observacoes': observacoes,
        'data_solicitacao': datetime.datetime.now().isoformat()
    }).execute()

    gr.Success("Solicitação enviada com sucesso!")

    return (
        "",          # nome
        "",          # email
        "",          # telefone
        "",          # empresa
        "Produto 1", # produto
        1,           # quantidade
        10,          # valor_unitario
        "Novo cliente",  # categoria
        ""           # observações
    )

def atualizar_preco(produto):
    precos = {
        "Produto 1": 10,
        "Produto 2": 20,
        "Produto 3": 30,
        "Produto 4": 40,
    }
    return precos.get(produto, 0)


# Interface de cadastro
with gr.Blocks(title="Sistema de Pedido de Orçamento", theme=gr.themes.Soft()) as app:
    
    gr.Markdown("# 🏢 Sistema de Pedido de Orçamento")
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("## 📝 Novo orçamento")
            
            nome = gr.Textbox(
                label="Nome Completo*",
                placeholder="Digite seu nome",
                max_lines=1
            )
            
            email = gr.Textbox(
                label="E-mail*",
                placeholder="nome@empresa.com",
                max_lines=1
            )
            
            telefone = gr.Textbox(
                label="Telefone",
                placeholder="(11) 99999-9999",
                max_lines=1
            )

            produto = gr.Dropdown(
                choices=["Produto 1", "Produto 2", "Produto 3", "Produto 4"],
                label="Produto",
                value="Produto 1"
            )

            valor_unitario = gr.Number(
                label="Valor Unitário",
                value=10,
                interactive=False
            )

            produto.change(
                fn=atualizar_preco,
                inputs=produto,
                outputs=valor_unitario
            )
            
            quantidade = gr.Number(
                label="Quantidade",
                value=1,
                precision=0,
                interactive=True
            )

            categoria = gr.Dropdown(
                choices=["Novo cliente", "Cliente ativo"],
                label="Categoria",
                value="Novo cliente"
            )

            empresa = gr.Textbox(
                label="Empresa",
                placeholder="",
                lines=3
            )

            observacoes = gr.Textbox(
                label="Observações",
                placeholder="Informações adicionais...",
                lines=3
            )
            
            btn_cadastrar = gr.Button("🔄 Enviar pedido de orçamento", variant="primary")
            
    
    # Conectar função ao botão
    btn_cadastrar.click(
        fn=cadastrar_cliente,
        inputs=[
            nome,
            email,
            telefone,
            empresa,
            produto,
            quantidade,
            valor_unitario,
            categoria,
            observacoes
        ],
        outputs=[
            nome,
            email,
            telefone,
            empresa,
            produto,
            quantidade,
            valor_unitario,
            categoria,
            observacoes
        ]
    )
    
# Lançar aplicação
app.launch(

    share=True              # Criar link público temporário
)


