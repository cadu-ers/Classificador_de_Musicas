import joblib
from utils.preprocessamento import limpar_texto

clf = joblib.load("models/modelo_nb.joblib")
vet = joblib.load("models/vetorizador.joblib")

def classificar_letra(texto):
    texto_limpo = limpar_texto(texto)
    vetor = vet.transform([texto_limpo])
    return clf.predict(vetor)[0]

if __name__ == "__main__":
    teste = """Baby, me atende..."""
    print("Gênero previsto:", classificar_letra(teste))