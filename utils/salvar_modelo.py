import joblib

def salvar_modelo(classifier, vectorizer, nome_arquivo="modelo_generos.pkl"):
    pacote = {
        "modelo": classifier,
        "vetorizador": vectorizer
    }
    joblib.dump(pacote, nome_arquivo)
    print(f"Modelo salvo em: {nome_arquivo}")