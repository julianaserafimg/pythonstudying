# pythonstudying
import pandas as pd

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

Informacoes_coletadas = []

while True:
    fala = input("Digite a fala da entrevista aqui (ou digite sair): ")
    if fala.lower() == "sair":
        break
    falatratada = fala.lower()
    categorias_encontradas = []
    palavras_encontradas = []
    for nome_categoria, palavras in categorias.items():
        for palavra in palavras:
            if palavra in falatratada:
                categorias_encontradas.append(nome_categoria)
                palavras_encontradas.append(palavra)
                break
    if not categorias_encontradas:
        categorias_encontradas = ["sem_categoria"]
    Informacoes_coletadas.append({
        "fala": fala,
        "categorias": ", ".join(categorias_encontradas),
        "palavras_encontradas": ", ".join(palavras_encontradas)
    })

df = pd.DataFrame(Informacoes_coletadas)
df.to_excel("falas_categorizadas.xlsx", index=False)
print("Arquivo salvo: falas_categorizadas.xlsx")
