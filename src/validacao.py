def validar_dados(df, CORES):
    erros = []

    # Cabeçalho esperado
    colunas_esperadas = ["Nome", "Turma", "Grupo", "Tablet", "Senha"]

    # Normaliza cabeçalho do dataframe
    colunas_df = [col.strip() for col in df.columns]

    # 1. Validar cabeçalho
    if colunas_df != colunas_esperadas:
        erros.append(
            f"Cabeçalho inválido. Esperado: {colunas_esperadas} | Encontrado: {colunas_df}"
        )
        return erros  # não faz sentido continuar se estrutura estiver errada

    # 2. Validar linha a linha
    for index, row in df.iterrows():
        linha_excel = index + 2  # considerando header na linha 1

        nome = str(row["Nome"]).strip()
        senha = str(row["Senha"]).strip()
        grupo = str(row["Grupo"]).strip()
        turma = str(row["Turma"]).strip()
        tablet = str(row["Tablet"]).strip()

        # Valida a existencia de campos vazios
        if not nome:
            erros.append(f"Linha {linha_excel}: nome vazio")

        if not senha:
            erros.append(f"Linha {linha_excel}: senha vazia")

        if not grupo:
            erros.append(f"Linha {linha_excel}: grupo vazio")

        if not turma:
            erros.append(f"Linha {linha_excel}: turma vazia")

        if not tablet:
            erros.append(f"Linha {linha_excel}: tablet vazio")

        # Valida senha
        if senha:
            # Verifica se tem 3 dígitos
            if len(senha) != 3:
                erros.append(f"Linha {linha_excel}: senha inválida (precisa ter 3 dígitos)")

            # Verifica se cada número está entre 1 e 6
            for digito in senha:
                if digito not in "123456":
                    erros.append(f"Linha {linha_excel}: dígito inválido na senha ({digito})")

        # Valida grupo
        if grupo and grupo not in CORES:
            erros.append(f"Linha {linha_excel}: grupo inválido ({grupo})")

    return erros