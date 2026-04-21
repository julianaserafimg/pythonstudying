# pythonstudying
import pandas as pd

# Esse é um código que fiz (estou aprendendo python) para organizar minha pesquisa de mestrado em Ciências Sociais, criando tabela em Excel com os dados organizados. O corpus tinha oito entrevistas extensas de cerca de quarenta minutos a uma hora. A análise foi feita em análise de conteúdo com definição de categorias pré-estabelecidas. Primeiro nomeio as categorias, as palavras e expressões que achei associadas a essas categorias.

categorias = {
    "invisibilizacao_violencia": [
        "delegacia", "justiça", "hospital", "upa", "unidade de saúde",
        "socorro", "descaso", "desassistida", "ninguém entrou em contato", "demorada"
    ],

    "relacao_institucional": [
        "aprosba", "casarão", "casarão da diversidade", "ong",
        "universidade", "pesquisa", "exame", "prep",
        "força feminina", "defensoria", "advogada", "ativista"
    ],

    "vulnerabilidade": [
        "risco", "carro", "arma", "ameaça", "calote",
        "sexualidade", "transfobia", "racismo", "discriminação",
        "pobre", "humilde", "preta", "travesti negra",
        "sem estudo", "quarta série", "abandonei a escola",
        "falta de oportunidade", "mercado de emprego",
        "expulsa de casa", "me colocou pra fora",
        "estupro", "violência sexual"
    ],

    "tratamento_sociedade": [
        "preconceito", "respeito", "sem valor", "pessoa sem valor",
        "humilhação", "olhar", "sociedade", "repúdio",
        "piada", "deboche", "constrangimento",
        "nome social", "banheiro feminino", "violência verbal"
    ],

    "pandemia": [
        "pandemia", "covid"
    ],

    "violencia_policial": [
        "polícia", "policial", "violência policial",
        "não pagou", "me enganou"
    ]
}

# Aqui é onde estarão os resultados. As falas vão sendo adicionadas aqui
Informacoes_coletadas = []

# utilizo o while True para criar um loop pedindo uma fala, dessa forma pude colar as falas de entrevistas transcritas para procurar categorias que norteassem minha análise (devidamente já estabelecidas)
while True:
    fala = input("Digite a fala da entrevista aqui (ou digite sair): ")

    if fala.lower() == "sair":
        break

    # Converte a fala para letras minúsculas, para que a busca por palavras anteriormente descritas nas falas das entrevistas não seja prejudicada por diferenças entre letras maiúsculas e minúsculas.
    falatratada = fala.lower()
    
    # Cada fala começa com listas vazias de categorias encontradas e palavras encontradas.
    categorias_encontradas = []
    palavras_encontradas = []

    # aqui procuro palavras que sinalizei durante a leitura qualitativa e tento defini-las em categorias pré-estabelecidas
    for nome_categoria, palavras in categorias.items():
        for palavra in palavras:
            if palavra in falatratada:
                categorias_encontradas.append(nome_categoria)
                palavras_encontradas.append(palavra)
                break

    # caso não seja encontrado nada nas falas digitadas
    if not categorias_encontradas:
        categorias_encontradas = ["sem_categoria"]

    # o resultado aqui é salvo
    Informacoes_coletadas.append({
        "fala": fala,
        "categorias": ", ".join(categorias_encontradas),
        "palavras_encontradas": ", ".join(palavras_encontradas)
    })

# aqui transformo os resultados objetivos em uma tabela
df = pd.DataFrame(Informacoes_coletadas)
df.to_excel("falas_categorizadas.xlsx", index=False)
print("Arquivo salvo: falas_categorizadas.xlsx")
