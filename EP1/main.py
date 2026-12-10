from pathlib import Path
import csv
import re

from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parent
DADOS = RAIZ / "dados"
SAIDA = RAIZ / "metadados" / "metadados.csv"
CLASSES = ["CANECA", "CHAVE", "ESCOVA", "RELOGIO", "TENIS"]
PADRAO = re.compile(r"^(?P<classe>[a-z]+)_obj(?P<obj>\d+)_(?P<local>interno|externo)_"
                    r"(?P<periodo>dia|noite)_r(?P<rep>\d+)\.jpg$")


FUNDOS = {
    "caneca_obj01_interno_dia_r1.jpg": ("madeira", "movel de madeira clara, parede branca"),
    "caneca_obj01_interno_dia_r2.jpg": ("pedra", "bancada de marmore bege"),
    "caneca_obj01_interno_noite_r1.jpg": ("tecido", "jogo americano trancado, fundo escuro"),
    "caneca_obj01_interno_noite_r2.jpg": ("madeira", "piso laminado, porta de madeira"),
    "caneca_obj01_interno_noite_r3.jpg": ("madeira", "piso laminado, parede e rodape claros"),
    "chave_obj01_externo_dia_r1.jpg": ("pedra", "granito"),
    "chave_obj01_externo_dia_r2.jpg": ("madeira", "madeira escura rajada"),
    "chave_obj01_externo_dia_r3.jpg": ("pedra", "piso cinza salpicado"),
    "chave_obj01_interno_dia_r1.jpg": ("liso", "superficie cinza lisa (bacia)"),
    "chave_obj01_interno_dia_r2.jpg": ("tecido", "tecido bege (linho)"),
    "chave_obj01_interno_dia_r3.jpg": ("madeira", "mesa de madeira envernizada"),
    "chave_obj01_interno_noite_r1.jpg": ("liso", "superficie branca lisa"),
    "chave_obj01_interno_noite_r2.jpg": ("couro", "couro preto texturizado"),
    "chave_obj01_interno_noite_r3.jpg": ("madeira", "laminado de madeira cinza"),
    "relogio_obj01_externo_dia_r1.jpg": ("madeira", "madeira clara"),
    "relogio_obj01_externo_dia_r2.jpg": ("pedra", "piso cinza salpicado"),
    "relogio_obj01_externo_dia_r3.jpg": ("pedra", "granito"),
    "relogio_obj01_externo_noite_r1.jpg": ("pedra", "piso escuro (asfalto)"),
    "relogio_obj01_externo_noite_r2.jpg": ("liso", "superficie marrom/cinza lisa"),
    "relogio_obj01_externo_noite_r3.jpg": ("pedra", "granito"),
    "relogio_obj01_interno_dia_r1.jpg": ("tecido", "tecido turquesa"),
    "relogio_obj01_interno_dia_r2.jpg": ("tecido", "tecido bege (linho)"),
    "relogio_obj01_interno_dia_r3.jpg": ("madeira", "madeira marrom"),
    "relogio_obj01_interno_noite_r1.jpg": ("tecido", "tecido turquesa"),
    "relogio_obj01_interno_noite_r2.jpg": ("liso", "superficie cinza lisa"),
    "relogio_obj01_interno_noite_r3.jpg": ("madeira", "madeira marrom"),
    "tenis_obj01_interno_noite_r1.jpg": ("madeira", "piso de madeira, fundo preto"),
    "tenis_obj01_interno_noite_r2.jpg": ("madeira", "piso claro, armario de madeira"),
    "tenis_obj01_interno_noite_r3.jpg": ("madeira", "prateleira de madeira, parede branca"),
    "caneca_obj01_interno_dia_r3.jpg": ("tecido", "toalha lilas, parede clara"),
    "caneca_obj01_externo_dia_r1.jpg": ("trancado", "mesa de fibra trancada, paisagem ao fundo"),
    "caneca_obj01_externo_dia_r2.jpg": ("trancado", "mesa de fibra trancada, paisagem ao fundo"),
    "caneca_obj01_externo_noite_r1.jpg": ("pedra", "piso de bloquete com musgo, muro"),
    "caneca_obj01_externo_noite_r2.jpg": ("pedra", "piso de bloquete, parede de azulejo branco"),
    "escova_obj01_interno_dia_r1.jpg": ("tecido", "tecido turquesa"),
    "escova_obj01_interno_dia_r2.jpg": ("madeira", "madeira marrom"),
    "escova_obj01_interno_dia_r3.jpg": ("pedra", "bancada de marmore bege"),
    "tenis_obj01_interno_dia_r1.jpg": ("tecido", "tapete cinza listrado, painel ripado de madeira"),
    "tenis_obj01_externo_dia_r1.jpg": ("ceramica", "piso ceramico bege, parede de azulejo"),
    "tenis_obj01_externo_dia_r2.jpg": ("pedra", "piso de bloquete, parede de azulejo branco"),
    "tenis_obj01_externo_noite_r1.jpg": ("trancado", "mesa de fibra trancada, varanda com luzes da cidade"),
}

CAMPOS = ["arquivo", "caminho", "classe", "objeto", "local", "periodo", "iluminacao",
          "repeticao", "fundo_categoria", "fundo_descricao",
          "linhas", "colunas", "bytes"]


def gerar_metadados():
    linhas = []
    for classe in CLASSES:
        for img in sorted((DADOS / classe).glob("*.jpg")):
            m = PADRAO.match(img.name)
            if not m:
                raise ValueError(f"Nome fora do padrao: {img}")
            with Image.open(img) as im:
                colunas, nlinhas = ImageOps.exif_transpose(im).size  # orientacao real
            cat, desc = FUNDOS[img.name]
            linhas.append({
                "arquivo": img.name,
                "caminho": img.relative_to(RAIZ).as_posix(),
                "classe": classe.lower(),
                "objeto": int(m["obj"]),
                "local": m["local"],
                "periodo": m["periodo"],
                "iluminacao": f"{m['local']}_{m['periodo']}",
                "repeticao": int(m["rep"]),
                "fundo_categoria": cat,
                "fundo_descricao": desc,
                "linhas": nlinhas,
                "colunas": colunas,
                "bytes": img.stat().st_size,
            })
    SAIDA.parent.mkdir(exist_ok=True)
    with open(SAIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(linhas)
    print(f"{len(linhas)} imagens -> {SAIDA}")


if __name__ == "__main__":
    gerar_metadados()
