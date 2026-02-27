from sklearn.model_selection import train_test_split

def split_dataset(df, text_col="letra_limpa", label_col=None):
    if label_col is None:
        raise ValueError("label_col precisa ser informado.")
    
    X = df[text_col]
    y = df[label_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test
