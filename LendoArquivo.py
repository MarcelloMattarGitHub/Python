# Função para ler o arquivo e imprimir as linhas com seus números
def ler_arquivo(caminho_arquivo):
    try:
        # Abre o arquivo no modo de leitura ('r')
        with open(caminho_arquivo, 'r') as arquivo:
            for numero_linha, linha in enumerate(arquivo, start=1):
             if numero_linha ==1 : # Itera sobre o arquivo, linha por linha
                   print("linha 1")
                   print("passei ",  numero_linha)
                   print(f"Linha {numero_linha}: {linha.strip()}")
                   f = open("/Users/marcellomattar/Documents/TesteArquivo/TesteNew.txt", "a")
                   f.write(linha)
                   #f.write("eu amo o meu filho Daniel")
             elif numero_linha ==100:f.close()
             else:
                 f.write(linha)
                  
             #f.write(linha)
                  
                
                 
    except FileNotFoundError:
         print(f"Erro: O arquivo '{caminho_arquivo}' não foi encontrado.")
    except Exception as e:
         print(f"Ocorreu um erro: {e}")
    print("vou fechar arquivo")
    
# Solicita o caminho do arquivo ao usuário
caminho = input("Digite o caminho do arquivo que deseja ler: ")

# Chama a função para ler o arquivo
ler_arquivo(caminho) #/Users/marcellomattar/Documents/TesteArquivo/Teste.txt