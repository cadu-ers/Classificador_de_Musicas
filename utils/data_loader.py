import pandas as pd
import os

def carregar_dataset():
    """
    Tenta carregar automaticamente um dataset Excel na pasta raiz do projeto.
    Procura por vários nomes possíveis para facilitar a vida do usuário.
    """
    possiveis = [
        "musicas.xlsx",
        "musicas.xls",
        "dataset.xlsx",
        "dataset_genero_musical.xlsx",
        "letras.xlsx"
    ]
    
    for fn in possiveis:
        if os.path.exists(fn):
            print(f"[OK] Dataset encontrado: {fn}")
            return pd.read_excel(fn)
    
    raise FileNotFoundError(
        "Nenhum arquivo Excel encontrado. "
        "Certifique-se de que o seu .xlsx está na pasta raiz do projeto."
    )


def detectar_coluna_texto(df):
    """
    Detecta automaticamente qual coluna possui o texto das letras.
    Primeiro tenta nomes comuns; se não achar, escolhe a coluna com maior média de caracteres.
    """
    candidatas = [
        'letra', 'musica', 'texto', 'lyrics', 'song', 'lyric',
        'musica_letra', 'musicas'
    ]

    # 1) Procurar nomes conhecidos
    for coluna in df.columns:
        if coluna.lower().strip() in candidatas:
            print(f"[OK] Coluna de texto detectada automaticamente: {coluna}")
            return coluna

    # 2) Procurar coluna mais longa (fallback)
    melhor = None
    melhor_tamanho = 0

    for coluna in df.columns:
        try:
            sample = df[coluna].dropna().astype(str)

            if len(sample) == 0:
                continue

            media = sample.map(len).mean()

            if media > melhor_tamanho and media > 20:  # 20 caracteres = texto real
                melhor = coluna
                melhor_tamanho = media
        except:
            continue

    if melhor is None:
        raise KeyError(
            "Nenhuma coluna de texto foi encontrada automaticamente. "
            "Verifique df.columns e escolha manualmente."
        )

    print(f"[OK] Coluna de texto selecionada por fallback: {melhor}")
    return melhor
