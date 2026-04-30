# 🎓 Gerador de Crachás e Gabaritos

Projeto para geração automatizada de crachás e folhas de gabarito a partir de uma planilha Excel com dados dos alunos.

---

## 📌 Funcionalidades

- Geração de **crachás individuais** com:
  - Nome do aluno
  - Turma
  - Grupo (cor)
  - Tablet
  - Senha representada por formas

- Geração de **PDF de impressão** com múltiplos crachás por página

- Geração de **gabarito por grupo** para uso das professoras

---

## ▶️ Como usar

### 1. Preparar o Excel

Coloque o arquivo em:

```data/Alunos.xlsx```

👉 Estrutura esperada do cabeçalho:

```Nome| Turma | Grupo | Tablet | Senha```

[📎 Modelo de planilha: ](https://docs.google.com/spreadsheets/d/1Trox-eWn5v4AvWDuXdZnV1s-0IkPUWyK/edit?usp=sharing&ouid=110767095383224114810&rtpof=true&sd=true) 

---

### 2. Executar o projeto

No terminal:

```bash
python src/main.py
```

---
### 3. Saídas geradas
output/crachas/ → imagens individuais

crachas.pdf → PDF para impressão

gabarito.pdf → folha de apoio por grupo

---
## ✅ Validações implementadas

O sistema valida automaticamente:
* Senha deve ter exatamente 3 dígitos
* Cada dígito deve estar entre 1 e 6
* Nenhuma coluna obrigatória pode estar vazia
* Grupo deve existir no dicionário de cores (CORES)
* Cabeçalho deve seguir o padrão esperado
Erros são retornados no formato:

```bash
Linha X: descrição do erro
```
---
## 📁 Estrutura do projeto
crachas-projeto/

├── src/

│   ├── main.py

│   ├── gerador.py

│   ├── validacao.py

│   └── config.py

├── assets/

│   ├── modelo.png

│   └── formas/

├── data/

├── output/

├── .gitignore

└── README.md
