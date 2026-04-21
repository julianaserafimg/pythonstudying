

Esse código foi de fundamental ajuda para a organização dos dados referentes a minha dissertação em Ciências Sociais. Apesar de ter analisado as falas das oito entrevistas manualmente, pude criar uma tabela no Excel de forma mais rápida utilizando esse código, ainda que seja um código simples. Foi pensado e executado utilizando o Visual Studio Code e a partir de unidades de registro (Bardin - palavras e expressões que trazem um núcleo de sentido).

COMO UTILIZAR

1. Instale o pandas: `pip install pandas`
2. Execute o código
3. Cole as falas das entrevistas quando o script pedir
4. Digite "sair" quando acabarem as falas que você quer analisar
5. O resultado será salvo em "falas_categorizadas.xlsx"

CATEGORIAS ANALISADAS:

- Invisibilização da violência - como a violência que as profissionais do sexo enfrentam na cidade de Salvador é invisibilizada
- Relação institucional - relação das entrevistadas com instituições como a APROSBA, hospitais etc
- Vulnerabilidade - contextos de vulnerabilidade (classe, gênero, raça)
- Tratamento da sociedade - como essas mulheres enxergam que a sociedade as trata
- Pandemia - o silêncio do Estado perante a população do baixo meretrício
- Violência policial - violência policial contra o exercício do baixo meretrício, associado à higienização urbana

CÓDIGO:
```python
import pandas as pd

# categorias construídas a partir da análise de conteúdo (Bardin)
# unidades de registro = palavras e expressões com núcleo de sentido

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

print("Digite as falas (ou 'sair' para encerrar):\n")

while True:
    fala = input("Fala: ")

    if fala.lower() == "sair":
        break

    falatratada = fala.lower()  # padronizo para facilitar a busca
    categorias_encontradas = []
    palavras_encontradas = []

    for nome_categoria, palavras in categorias.items():
        for palavra in palavras:
            if palavra in falatratada:
                categorias_encontradas.append(nome_categoria)
                palavras_encontradas.append(palavra)
                break  # evita repetir a mesma categoria várias vezes

    if not categorias_encontradas:
        categorias_encontradas = ["sem_categoria"]

    Informacoes_coletadas.append({
        "fala": fala,
        "categorias": ", ".join(categorias_encontradas),
        "palavras_encontradas": ", ".join(palavras_encontradas)
    })

df = pd.DataFrame(Informacoes_coletadas)
df.to_excel("falas_categorizadas.xlsx", index=False)

print("Pronto! Arquivo salvo como 'falas_categorizadas.xlsx'")
