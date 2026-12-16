import pandas as pd
import re
from pathlib import Path

# Nomeio as categorias em listas em um dicionário. As categorias aqui funcionam como nome de listas que contém palavras-chave.  

categorias = {
    "invisibilizacao_violencia": [
        "delegacia", "justiça", "hospital", "upa", 
        "unidade de saúde", "socorro", "descaso", 
        "desassistida", "ninguém entrou em contato", "demorada"
    ],

    "relacao_institucional": [
        "aprosba", "casarão", "casarão da diversidade", 
        "ong", "universidade", "pesquisa", "exame", 
        "prep", "força feminina", "defensoria",
        "advogada", "ativista"
    ],

    "vulnerabilidade": [
        "risco", "carro", "arma", "ameaça", "calote",
        "sexualidade", "transfobia", "racismo",
        "discriminação", "pobre", "humilde", "preta",
        "travesti negra", "sem estudo", "quarta série",
        "abandonei a escola", "falta de oportunidade",
        "mercado de emprego", "expulsa de casa",
        "me colocou pra fora", "estupro", "violência sexual"
    ],

    "tratamento_sociedade": [
        "preconceito", "respeito", "sem valor",
        "pessoa sem valor", "humilhação", "olhar",
        "sociedade", "repúdio", "piada", "deboche",
        "constrangimento", "nome social",
        "banheiro feminino", "violência verbal"
    ],

    "pandemia": [
        "pandemia", "covid"
    ],

    "violencia_policial": [
        "polícia", "policial", "violência policial",
        "não pagou", "me enganou"
    ]
}

informacoes_coletadas = []

print("Digite as falas (ou 'sair' para encerrar):\n")

while True:
    fala = input("Fala: ")

    if fala.strip().lower() == "sair":
        break

    if not fala.strip():
        print("Digite uma fala válida.")
        continue

    # Importante normalizar textualmente, para que não tenham letras maiúsculas.

    falatratada = " ".join(fala.lower().split())

    categorias_encontradas = []
    palavras_encontradas = []

    # Uma mesma fala pode aparecer em mais de uma categoria.

    for nome_categoria, palavras in categorias.items():
        for palavra in palavras:
    # Reduzir falsos positivos
            if re.search(rf"\b{re.escape(palavra)}\b", falatratada):

    # Evitar duplicidades

                if nome_categoria not in categorias_encontradas:
                    categorias_encontradas.append(nome_categoria)

                if palavra not in palavras_encontradas:
                    palavras_encontradas.append(palavra)

    if not categorias_encontradas:
        categorias_encontradas = ["sem_categoria"]

    informacoes_coletadas.append({
        "fala": fala,
        "categorias": ", ".join(categorias_encontradas),
        "palavras_encontradas": ", ".join(palavras_encontradas)
    })

if informacoes_coletadas:
# Sistematizar em tabelas para melhor análise 
    df = pd.DataFrame(informacoes_coletadas)

    arquivo = Path("falas_categorizadas.xlsx")
    contador = 1

    while arquivo.exists():
        arquivo = Path(f"falas_categorizadas_{contador}.xlsx")
        contador += 1

    try:
        with pd.ExcelWriter(arquivo, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Falas")

            planilha = writer.sheets["Falas"]

            for linha in planilha.iter_rows(min_row=2):
                for celula in linha:
                    if isinstance(celula.value, str):
                        celula.data_type = "s"

        print(f"Pronto! Arquivo salvo como '{arquivo}'.")

    except OSError as erro:
        print(f"Erro ao salvar o arquivo: {erro}")

else:
    print("Nenhuma fala foi registrada.")

# Ainda assim, o sentido das falas dependem dos contextos que foram produzidas.

