# Visão Computacional — Exercícios Programados (EPs)

Repositório com os Exercícios Programados da disciplina de **Visão Computacional**
(Profa. Silvia Dias — IPRJ/UERJ).

| EP | Tema | Conteúdo |
|---|---|---|
| [EP1](EP1/) | Base de imagens de objetos da casa | Dataset próprio, metadados em CSV, tabela sumária e visualização *MNIST-like* |

---

## EP1 — Base de imagens de objetos da casa

Construção de um dataset de fotos de objetos domésticos, capturados em diferentes
condições de **iluminação** (dentro/fora de casa × dia/noite) e sobre diferentes
**fundos**, com repetições de cada situação.

**Objetivos**

1. Criar a base de imagens com 5 classes: **caneca, chave, escova de dente, relógio e tênis**.
2. Organizar a base em diretórios: **dados + metadados**.
3. Ler a base, publicar a **Tabela Sumária dos Dados** e visualizá-la com funções *MNIST-like*.

### Estrutura

```
EP1/
├── dados/                  # imagens JPEG, uma pasta por classe
│   ├── CANECA/
│   ├── CHAVE/
│   ├── ESCOVA/
│   ├── RELOGIO/
│   └── TENIS/
├── metadados/
│   └── metadados.csv       # uma linha por imagem
├── main.py                 # gera metadados.csv a partir de dados/
└── EP1.ipynb               # leitura, tabelas sumárias e visualizações
```

### Metadados

Os metadados estão representados de duas formas:

**1. Nome do arquivo**

```
<classe>_obj<NN>_<interno|externo>_<dia|noite>_r<K>.jpg
```

Exemplo: `relogio_obj01_externo_noite_r2.jpg` → objeto 01 da classe relógio,
fora de casa, à noite, 2ª repetição.

**2. Arquivo CSV** — [`EP1/metadados/metadados.csv`](EP1/metadados/metadados.csv)

| Coluna | Significado |
|---|---|
| `arquivo`, `caminho` | nome e caminho relativo da imagem |
| `classe`, `objeto` | rótulo e identificador do objeto dentro da classe |
| `local`, `periodo`, `iluminacao` | {interno, externo} × {dia, noite} — as 4 condições de iluminação |
| `repeticao` | repetição (1–3) dentro da mesma condição |
| `fundo_categoria`, `fundo_descricao` | tipo de fundo (madeira, pedra, tecido, …) e descrição livre |
| `linhas`, `colunas` | resolução, já considerando a orientação EXIF |
| `bytes` | tamanho do arquivo |

### Resumo da base

- **41 imagens**, 5 classes, 1 objeto por classe, ~50,5 MB
- Formato JPEG (RGB, 8 bits); resoluções de 1600×1200 até 4032×3024
- 7 categorias de fundo: madeira, pedra, tecido, liso, couro, trançado, cerâmica

Imagens por classe e condição de iluminação:

| Classe | interno/dia | interno/noite | externo/dia | externo/noite | Total |
|---|:-:|:-:|:-:|:-:|:-:|
| caneca  | 3 | 3 | 2 | 2 | 10 |
| chave   | 3 | 3 | 3 | 0 | 9 |
| escova  | 3 | 0 | 0 | 0 | 3 |
| relógio | 3 | 3 | 3 | 3 | 12 |
| tênis   | 1 | 3 | 2 | 1 | 7 |
| **Total** | **13** | **12** | **10** | **6** | **41** |

> A base ainda não cobre todas as combinações previstas (3 repetições em cada
> uma das 4 condições). O notebook lista as lacunas na seção 3.3.

### O que o notebook faz

1. **Leitura da base** a partir do CSV (clona o repositório se for aberto fora dele, p.ex. no Colab).
2. **Tabela Sumária** global e por classe (objetos, fundos, iluminações, repetições, amostras).
3. **Cobertura** da base em relação à especificação.
4. **Visualização *MNIST-like***: `load_data()` devolve `(X, y, meta)`, com cada imagem
   corrigida pela orientação EXIF, encaixada num quadrado sem distorção e reduzida
   (28×28 em tons de cinza ou 96×96 colorida). Inclui grid de amostras por classe,
   uma amostra como matriz de pixels, imagem média por classe, grade
   iluminação × repetição e histogramas de intensidade por iluminação.

---

## Como executar

Requer Python 3.10+.

```bash
git clone https://github.com/LucasRodriguesEstorckPinto/VISAO_-COMPUTACIONAL.git
cd VISAO_-COMPUTACIONAL
pip install -r requirements.txt
```

Regenerar os metadados (após adicionar ou renomear imagens):

```bash
cd EP1
python main.py
```

> Ao adicionar uma imagem, siga o padrão de nome acima e inclua a descrição do
> fundo no dicionário `FUNDOS` em [`EP1/main.py`](EP1/main.py); o script falha se
> algum nome estiver fora do padrão.

Abrir o notebook:

```bash
jupyter notebook EP1/EP1.ipynb
```

## Licença

Distribuído sob a licença MIT — veja [LICENSE](LICENSE).
