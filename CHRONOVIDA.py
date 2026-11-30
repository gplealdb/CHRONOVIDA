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


# ==========================================
# FUNÇÃO PARA CALCULAR A IDADE
# ==========================================

# Converte o texto "DD/MM/AAAA" em um objeto datetime.
# Se o formato estiver errado, gera um ValueError
def parse_data(texto_data):
    partes = texto_data.strip().split("/")
    if len(partes) != 3:
        raise ValueError("Formato inválido")
    dia, mes, ano = (int(p) for p in partes)
    return datetime(ano, mes, dia)


# Abre uma janelinha com um calendário para escolher a data.
# "campo" é a caixa de texto que vai receber a data escolhida.
# (Trocamos o DateEntry por esta janela porque o calendário suspenso dele
# fechava sozinho depois da primeira escolha)
def abrir_calendario(campo):
    topo = Toplevel(janela)                 # janela extra, por cima da principal
    topo.title("Escolha a data")
    topo.resizable(False, False)
    topo.configure(bg=cor_corpo)

    # Começa no mês da data que já está no campo (ou em hoje, se estiver inválida)
    try:
        data_atual = parse_data(campo.get())
    except ValueError:
        data_atual = datetime.now()

    calendario = Calendar(
        topo,
        selectmode="day",
        date_pattern="dd/mm/yyyy",
        year=data_atual.year,
        month=data_atual.month,
        day=data_atual.day,
        background=cor_roxo,
        foreground=cor_branco
    )
    calendario.pack(padx=15, pady=15)

    # Ao clicar em SELECIONAR: copia a data para o campo e fecha a janelinha
    def confirmar():
        campo.delete(0, END)
        campo.insert(0, calendario.get_date())
        topo.destroy()

    Button(
        topo,
        text="SELECIONAR",
        command=confirmar,
        relief="flat",
        cursor="hand2",
        font=("Verdana", 10, "bold"),
        bg=cor_topo,
        fg=cor_amarelo
    ).pack(pady=(0, 15))

    topo.transient(janela)                  # fica sempre na frente da principal
    topo.grab_set()                         # só permite clicar nela até fechar


# Função ligada ao botão "Calcular": é executada quando o usuário clica
def calcular():
    # 1) Lê as duas datas dos campos e tenta converter
    try:
        data_inicial = parse_data(cal_inicial.get())
        data_nascimento = parse_data(cal_nascimento.get())
    except ValueError:
        messagebox.showerror(
            "Data inválida",
            "Informe datas válidas no formato DD/MM/AAAA."
        )
        return

    # 2) Validação: nascimento não pode ser depois da data inicial
    if data_nascimento > data_inicial:
        messagebox.showerror(
            "Erro",
            "A data de nascimento não pode ser posterior à data inicial!"
        )
        return

    # 3) Calcula a diferença em anos, meses e dias
    diferenca = relativedelta(data_inicial, data_nascimento)

    # 4) Descobre o dia da semana em que a pessoa nasceu
    dia_semana = DIAS_SEMANA[data_nascimento.weekday()]
    artigo = "um" if dia_semana in ("sábado", "domingo") else "uma"

    # 5) Verifica se o ano de nascimento foi bissexto
    ano_nasc = data_nascimento.year
    if eh_bissexto(ano_nasc):
        texto_bissexto = f"{ano_nasc} é um ano bissexto"
    else:
        texto_bissexto = f"{ano_nasc} não é um ano bissexto"

    # 6) Mostra os resultados nos labels da tela
    l_app_anos["text"] = diferenca.years
    l_app_meses["text"] = diferenca.months
    l_app_dias["text"] = diferenca.days
    l_dia_nascimento["text"] = f"Nasceu em {artigo} {dia_semana}"
    l_bissexto["text"] = texto_bissexto


# ==========================================
# CAMPOS DE SELEÇÃO DE DATA
# (layout novo: texto em cima, campo embaixo)
# ==========================================

# Data inicial (a data de referência, normalmente hoje)
l_data_inicial = Label(
    frame_baixo,
    text="DATA INICIAL",
    relief="flat",
    anchor="w",
    font=("Verdana", 9, "bold"),
    bg=cor_corpo,
    fg=cor_topo
)
l_data_inicial.place(x=40, y=20)

cal_inicial = Entry(
    frame_baixo,
    width=20,
    font=("Verdana", 11),
    justify="center",
    relief="solid",
    borderwidth=1
)
cal_inicial.insert(0, datetime.now().strftime("%d/%m/%Y"))   # começa com a data de hoje
cal_inicial.place(x=40, y=45)

# Botão que abre o calendário para este campo
b_cal_inicial = Button(
    frame_baixo,
    text="Calendário",
    command=lambda: abrir_calendario(cal_inicial),
    relief="flat",
    cursor="hand2",
    font=("Verdana", 8, "bold"),
    bg=cor_roxo,
    fg=cor_branco
)
b_cal_inicial.place(x=270, y=44)

# Data de nascimento
l_data_nascimento = Label(
    frame_baixo,
    text="DATA DE NASCIMENTO",
    relief="flat",
    anchor="w",
    font=("Verdana", 9, "bold"),
    bg=cor_corpo,
    fg=cor_topo
)
l_data_nascimento.place(x=40, y=90)

cal_nascimento = Entry(
    frame_baixo,
    width=20,
    font=("Verdana", 11),
    justify="center",
    relief="solid",
    borderwidth=1
)
cal_nascimento.insert(0, datetime.now().strftime("%d/%m/%Y"))   # começa com a data de hoje
cal_nascimento.place(x=40, y=115)

# Botão que abre o calendário para este campo
b_cal_nascimento = Button(
    frame_baixo,
    text="Calendário",
    command=lambda: abrir_calendario(cal_nascimento),
    relief="flat",
    cursor="hand2",
    font=("Verdana", 8, "bold"),
    bg=cor_roxo,
    fg=cor_branco
)
b_cal_nascimento.place(x=270, y=114)


# ==========================================
# BOTÃO CALCULAR
# (agora fica ANTES dos resultados, layout novo)
# ==========================================

# command=calcular -> o clique chama a função calcular()
b_calcular = Button(
    frame_baixo,
    command=calcular,
    text="CALCULAR IDADE",
    width=26,
    height=2,
    relief="flat",
    overrelief="ridge",
    cursor="hand2",
    font=("Verdana", 11, "bold"),
    bg=cor_topo,
    fg=cor_amarelo
)
b_calcular.place(relx=0.5, y=190, anchor="center")


# ==========================================
# RESULTADOS: ANOS, MESES E DIAS
# (3 cards coloridos lado a lado)
# ==========================================

# ---- Card dos ANOS ----
card_anos = Frame(frame_baixo, width=100, height=110, bg=cor_roxo)
card_anos.place(x=20, y=240)

l_app_anos = Label(
    card_anos,
    text="--",
    anchor="center",
    font=("Verdana", 28, "bold"),
    bg=cor_roxo,
    fg=cor_branco
)
l_app_anos.place(relx=0.5, y=40, anchor="center")

l_app_anos_nome = Label(
    card_anos,
    text="ANOS",
    anchor="center",
    font=("Verdana", 10, "bold"),
    bg=cor_roxo,
    fg=cor_amarelo
)
l_app_anos_nome.place(relx=0.5, y=85, anchor="center")

# ---- Card dos MESES ----
card_meses = Frame(frame_baixo, width=100, height=110, bg=cor_rosa)
card_meses.place(x=140, y=240)

l_app_meses = Label(
    card_meses,
    text="--",
    anchor="center",
    font=("Verdana", 28, "bold"),
    bg=cor_rosa,
    fg=cor_branco
)
l_app_meses.place(relx=0.5, y=40, anchor="center")

l_app_meses_nome = Label(
    card_meses,
    text="MESES",
    anchor="center",
    font=("Verdana", 10, "bold"),
    bg=cor_rosa,
    fg=cor_branco
)
l_app_meses_nome.place(relx=0.5, y=85, anchor="center")

# ---- Card dos DIAS ----
card_dias = Frame(frame_baixo, width=100, height=110, bg=cor_turquesa)
card_dias.place(x=260, y=240)

l_app_dias = Label(
    card_dias,
    text="--",
    anchor="center",
    font=("Verdana", 28, "bold"),
    bg=cor_turquesa,
    fg=cor_branco
)
l_app_dias.place(relx=0.5, y=40, anchor="center")

l_app_dias_nome = Label(
    card_dias,
    text="DIAS",
    anchor="center",
    font=("Verdana", 10, "bold"),
    bg=cor_turquesa,
    fg=cor_topo
)
l_app_dias_nome.place(relx=0.5, y=85, anchor="center")


# ==========================================
# DIA DA SEMANA E ANO BISSEXTO
# ==========================================

# Mostra em qual dia da semana a pessoa nasceu
l_dia_nascimento = Label(
    frame_baixo,
    text="",
    relief="flat",
    anchor="center",
    font=("Verdana", 11, "bold"),
    bg=cor_corpo,
    fg=cor_roxo
)
l_dia_nascimento.place(relx=0.5, y=385, anchor="center")

# Mostra se o ano de nascimento foi bissexto
l_bissexto = Label(
    frame_baixo,
    text="",
    relief="flat",
    anchor="center",
    font=("Verdana", 10),
    bg=cor_corpo,
    fg=cor_topo
)
l_bissexto.place(relx=0.5, y=415, anchor="center")

# Rodapé com os créditos da dupla
l_creditos = Label(
    frame_baixo,
    text="Feito por: Getúlio Portela Leal e José Adriano Moreira",
    anchor="center",
    font=("Verdana", 8),
    bg=cor_corpo,
    fg=cor_roxo
)
l_creditos.place(relx=0.5, y=450, anchor="center")


# ==========================================
# INICIALIZAÇÃO DA INTERFACE
# ==========================================

# mainloop() mantém a janela aberta, esperando os cliques do usuário
janela.mainloop()

