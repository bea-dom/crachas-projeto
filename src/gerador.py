from email.mime import base
import os
import re
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def senha_para_formas(senha):
    BASE_DIR = os.path.dirname(os.path.dirname(__file__))
    ASSETS_DIR = os.path.join(BASE_DIR, "assets")
    
    senha = str(senha)
    caminhos = []

    for digito in senha:
        caminho = os.path.join(ASSETS_DIR, f"formas/{digito}.PNG")
        caminhos.append(caminho)

    return caminhos

def gerar_cracha(nome, turma, grupo, tablet, formas,CORES):
    BASE_DIR = os.path.dirname(os.path.dirname(__file__))
    ASSETS_DIR = os.path.join(BASE_DIR, "assets")
    
    base = Image.open(os.path.join(ASSETS_DIR, "modelo.png")).convert("RGBA")
    draw = ImageDraw.Draw(base)

    largura, altura = base.size

    # FONTES
    fonte_nome = ImageFont.truetype(os.path.join(ASSETS_DIR, "arialbd.ttf"), 60)
    fonte_info = ImageFont.truetype(os.path.join(ASSETS_DIR, "arial.ttf"), 50)

    # CIRCULO DO GRUPO  - Baseado no
    cor = CORES.get(grupo, (0, 0, 0))

    x1, y1 = 820, 75
    x2, y2 = 945, 190

    draw.ellipse((x1, y1, x2, y2), fill=cor)

    # NOME CENTRALIZADO
    bbox = draw.textbbox((0, 0), nome, font=fonte_nome)
    largura_texto = bbox[2] - bbox[0]

    x_nome = (largura - largura_texto) // 2
    y_nome = 250  # ajuste fino se necessário

    draw.text((x_nome, y_nome), nome, fill="#27337b", font=fonte_nome)

    # TURMA (lado esquerdo inferior)
    draw.text((70, 520), f"Turma {turma}", fill="#80277f", font=fonte_info)

    # TABLET (lado direito inferior)
    draw.text((largura - 250, 520), f"Tablet {tablet}", fill="#80277f", font=fonte_info)

    # FORMAS (dentro da área que você definiu)
    x_inicio = 290
    y_inicio = 320

    largura_area = 750 - 290
    espaco = largura_area // 3  # divide espaço igualmente

    tamanho_forma = 130

    x = x_inicio

    for caminho in formas:
        img_forma = Image.open(caminho).convert("RGBA")
        img_forma = img_forma.resize((tamanho_forma, tamanho_forma))

        base.paste(img_forma, (int(x), y_inicio), img_forma)

        x += espaco

    # salvar
    nome_limpo = re.sub(r'[^a-zA-Z0-9]', '_', nome)
    nome_arquivo = f"cracha_{nome_limpo}.png"
    
    output_path = os.path.join("output", "crachas", nome_arquivo)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    base.save(output_path)

    return output_path

def gerar_pdf(lista_imagens, nome_pdf="crachas.pdf"):
    c = canvas.Canvas(nome_pdf, pagesize=A4)

    largura_pagina, altura_pagina = A4

    margem = 40

    # área útil
    largura_util = largura_pagina - 2 * margem
    altura_util = altura_pagina - 2 * margem

    # grid
    colunas = 2
    linhas = 4

    largura_cracha = largura_util / colunas
    altura_cracha = altura_util / linhas

    for i, caminho in enumerate(lista_imagens):
        img = Image.open(caminho)
        largura_img, altura_img = img.size

        # escala proporcional
        proporcao = min(largura_cracha / largura_img, altura_cracha / altura_img)
        nova_largura = largura_img * proporcao
        nova_altura = altura_img * proporcao

        # posição no grid (AGORA COM MARGEM)
        col = i % colunas
        lin = (i // colunas) % linhas

        x = margem + col * largura_cracha
        y = altura_pagina - margem - ((lin + 1) * altura_cracha)

        c.drawImage(caminho, x, y, width=nova_largura, height=nova_altura)

        # nova página a cada 8
        if (i + 1) % (colunas * linhas) == 0:
            c.showPage()

    c.save()

def gerar_gabarito(df, nome_pdf="gabarito.pdf"):
    c = canvas.Canvas(nome_pdf, pagesize=A4)

    largura_pagina, altura_pagina = A4

    margem = 40

    largura_util = largura_pagina - 2 * margem
    altura_util = altura_pagina - 2 * margem

    colunas = 3
    linhas = 8

    largura_celula = largura_util / colunas
    altura_celula = altura_util / linhas

    grupos = df.groupby("Grupo")

    for grupo, dados in grupos:
        # título do grupo
        c.setFont("Helvetica-Bold", 14)
        c.drawString(margem, altura_pagina - 25, f"Grupo: {grupo}")

        c.setFont("Helvetica", 10)

        for i, (_, row) in enumerate(dados.iterrows()):
            col = i % colunas
            lin = (i // colunas) % linhas

            x = margem + col * largura_celula
            y = altura_pagina - margem - ((lin + 1) * altura_celula)
            y_topo = y + altura_celula - 10

            # Tablet
            c.drawString(x + 5, y_topo, f"Tablet {row['Tablet']}")

            # Formas
            formas = senha_para_formas(row["Senha"])

            x_forma = x + 5
            y_formas = y_topo - 30

            for caminho in formas:
                c.drawImage(caminho, x_forma, y_formas, width=25, height=25)
                x_forma += 28

            # Nome (logo abaixo das formas)
            c.drawString(x + 5, y_formas - 15, row["Nome"])

            # quebra de página dentro do grupo
            if (i + 1) % (colunas * linhas) == 0:
                c.showPage()
                c.setFont("Helvetica", 10)

        # nova página ao trocar de grupo
        c.showPage()

    c.save()