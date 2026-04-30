import pandas as pd
from validacao import validar_dados
from gerador import senha_para_formas, gerar_cracha, gerar_pdf
from config import CORES
from gerador import gerar_gabarito

df = pd.read_excel("data/Alunos.xlsx")
df.columns = df.columns.str.strip()

erros = validar_dados(df, CORES)

if erros:
    for erro in erros:
        print(erro)
else:
    imagens = []

    for _, row in df.iterrows():
        formas = senha_para_formas(str(row["Senha"]))
        
        img = gerar_cracha(
            row["Nome"],
            row["Turma"],
            row["Grupo"],
            row["Tablet"],
            formas,
            CORES
        )

        imagens.append(img)  # ou caminho completo dependendo do retorno

    gerar_pdf(imagens)
    gerar_gabarito(df)