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
