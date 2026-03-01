from tkinter import Tk
from tkinter.filedialog import askopenfilename

# Função para abrir uma janela de diálogo e selecionar o arquivo
def selecionar_arquivo():
    Tk().withdraw()  # Oculta a janela principal do Tkinter
    caminho_arquivo = askopenfilename()  # Abre a janela de seleção de arquivo
    return caminho_arquivo

# Chama a função e exibe o caminho selecionado
caminho = selecionar_arquivo()
print(f"O caminho do arquivo selecionado é: {caminho}")