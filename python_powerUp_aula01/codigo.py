# Passo a Passo do projeto
# Passo 1: Entrar no sistema da empresa
    # https://dlp.hashtagtreinamentos.com/python/intensivao/login
import pyautogui
import time

pyautogui.PAUSE = 0.5

# pyautogui.click -> clcar em algu lugar da tela
# pyautogui.write -> escrever um texto
# pyautogui.press -> pressionar uma tecla do teclado

# Abrir o navegaor (opera)
pyautogui.press("win")
pyautogui.write("opera")
pyautogui.press("enter")

# entrar no site
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.write(link)
pyautogui.press("enter")

# dar uma pausa um pouco maior ( 3 segundos )
time.sleep(3)

# Passo 2: Fazer login
pyautogui.click(x=851, y=354)
pyautogui.write("exemplo@gmail.com")
pyautogui.press("tab")
pyautogui.write("senha123")
pyautogui.click(x=977, y=516)
time.sleep(3)
# Passo 3: Importar a base de dados
import pandas as pd
tabela = pd.read_csv("produtos.csv")

print(tabela)

# Passo 4: Cadastrar um produto
# para cada linha da minha tabela
for linha in tabela.index:

    # clicar no primeiro campo
    pyautogui.click(x=906, y=239)

    # codigo do produto
    codigo = tabela.loc[linha, "codigo"]

    pyautogui.write(codigo)
    pyautogui.press("tab")

    # marca
    pyautogui.write(tabela.loc[linha, "marca"])
    pyautogui.press("tab")
    # tipo
    pyautogui.write(tabela.loc[linha, "tipo"])
    pyautogui.press("tab")
    # categoria
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    # preço
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    # custo
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    # obs
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(obs)
    pyautogui.press("tab")
    # enviar
    pyautogui.press("enter")
    pyautogui.scroll(5000)

# Passo 5: Repetir o processo de cadastro até acabar