import pyautogui
import time
import pandas as pd
# write => excreve um texto
# press => aperta uma tecla
#hotekey => aperta um atalho
#press => combinação de teclas 

aplicativo = "https://dlp.hashtagtreinamentos.com/python/intensivao/login" # defino o aplicativo dentro da variavel APLICATIVO
pyautogui.PAUSE = 0.6
# Passo 1 -> acessar o aplicativo
pyautogui.press("win")
pyautogui.write("google chrome")
pyautogui.press("enter")
time.sleep(3)
pyautogui.write(aplicativo)
pyautogui.press("enter")
time.sleep(3)
pyautogui.click(x=772, y=383)
# Passo 2 -> Acessar o aplicativo 
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press('tab')
pyautogui.write('sua senha')
pyautogui.press('tab')
pyautogui.press('enter')
time.sleep(5)
pyautogui.click(x=766, y=257)
# Passo 3 -> Preencher a tabela 
tabela = pd.read_csv('produtos.csv')

print(tabela)
# Passo 4 -> Preencher a tabela involuntariamente
for linha in tabela.index:

    codigo = tabela.loc[linha, 'codigo']
    pyautogui.write(str(codigo))
    pyautogui.press('tab')

    pyautogui.write(str(tabela.loc[linha, 'marca']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'tipo']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'categoria']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'preco_unitario']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'custo']))
    pyautogui.press('tab')

    obs = tabela.loc[linha, 'obs']
    if not pd.isna(obs): #Verifica se há campos em branco e ignora
        pyautogui.write(str(tabela.loc[linha, 'obs']))
    pyautogui.press('tab')
    pyautogui.click(x=874, y=917)
    
    pyautogui.scroll(1000) # Quando é positivo: Rola o scroll para cima, quando é negativo, rola o scroll para baixo
    time.sleep(3)
    pyautogui.click(x=766, y=257)



    





