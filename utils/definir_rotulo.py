def detect_label_column(df):
    for candidate in ['genero', 'gênero', 'genre', 'label', 'class', 'categoria']:
        if candidate in df.columns:
            return candidate
    raise KeyError("Coluna de gênero não encontrada automaticamente.")
