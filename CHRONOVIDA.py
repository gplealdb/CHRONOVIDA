# ==========================================================
# CHRONOVIDA - Calculadora de Idade
# Trabalho da 4ª Avaliação - Lógica, Algoritmos e Programação
# Baseado no projeto "Calculadora de Idade" do canal Usando Python
# Versão personalizada pela dupla (nome, cores e layout novos)
# ==========================================================

# --- Bibliotecas usadas ---
from datetime import datetime                      # trabalhar com datas
from tkinter import *                              # biblioteca da interface gráfica
from tkinter import messagebox                     # caixas de aviso (erros)
from dateutil.relativedelta import relativedelta   # diferença entre datas em anos/meses/dias
from tkcalendar import Calendar                    # calendário para escolher a data

# ==========================================
# DEFINIÇÃO DAS CORES (paleta nova da dupla)
# ==========================================

cor_topo = "#1b1340"       # azul-noite (fundo do cabeçalho e texto escuro)
cor_corpo = "#f5f3ff"      # lavanda bem clara (fundo da área principal)
cor_roxo = "#7c3aed"       # card dos anos
cor_rosa = "#ec4899"       # card dos meses
cor_turquesa = "#14b8a6"   # card dos dias
cor_amarelo = "#facc15"    # destaque (nome do app e botão)
cor_branco = "#ffffff"     # branco

# Tupla com os dias da semana (a posição 0 é segunda-feira,
# igual ao que a função weekday() devolve)
DIAS_SEMANA = (
    "segunda-feira",
    "terça-feira",
    "quarta-feira",
    "quinta-feira",
    "sexta-feira",
    "sábado",
    "domingo",
)


# Função que verifica se um ano é bissexto
# Regra: divisível por 4 e não por 100, OU divisível por 400
def eh_bissexto(ano: int) -> bool:
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)


# ==========================================
# CRIAÇÃO DA JANELA PRINCIPAL
# ==========================================

janela = Tk()                          # cria a janela
janela.title("ChronoVida")             # título da janela (nome novo do app)
janela.geometry("380x620")             # largura x altura (maior que a original)
janela.resizable(False, False)         # impede de redimensionar
janela.configure(bg=cor_corpo)         # cor de fundo da janela


# ==========================================
# CRIAÇÃO DOS FRAMES (divisões da janela)
# ==========================================

# Frame de cima: cabeçalho com o nome do app
frame_cima = Frame(
    janela,
    width=380,
    height=150,
    bg=cor_topo,
    relief="flat"
)
frame_cima.grid(row=0, column=0)

# Frame de baixo: campos, botão e resultados
frame_baixo = Frame(
    janela,
    width=380,
    height=470,
    bg=cor_corpo,
    relief="flat"
)
frame_baixo.grid(row=1, column=0)


# ==========================================
# LABELS DO CABEÇALHO
# ==========================================

# Nome do aplicativo (aparece na interface, como o professor pediu)
l_nome = Label(
    frame_cima,
    text="ChronoVida",
    relief="flat",
    anchor="center",
    font=("Verdana", 30, "bold"),
    bg=cor_topo,
    fg=cor_amarelo
)
l_nome.place(relx=0.5, y=55, anchor="center")

# Frase de apoio abaixo do nome
l_subtitulo = Label(
    frame_cima,
    text="descubra quanto tempo você já viveu",
    relief="flat",
    anchor="center",
    font=("Verdana", 10),
    bg=cor_topo,
    fg=cor_branco
)
l_subtitulo.place(relx=0.5, y=105, anchor="center")
