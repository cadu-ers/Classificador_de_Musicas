import joblib
from utils.preprocessamento import limpar_texto

# Carregar modelo e vetorizador
try:
    clf = joblib.load("models/modelo_nb.joblib")
    vet = joblib.load("models/vetorizador.joblib")

except FileNotFoundError:
    print("❌ ERRO: Arquivos do modelo não encontrados!")
    print("Verifique se modelo_nb.joblib e vetorizador.joblib estão na pasta /models")
    exit()

def classificar_letra(texto):
    texto_limpo = limpar_texto(texto)
    vetor = vet.transform([texto_limpo])
    genero = clf.predict(vetor)[0]
    return genero

if __name__ == "__main__":
    print("=== CLASSIFICADOR DE GÊNERO MUSICAL ===")
    print("Digite a letra da música (É importante que a letra seja digitada em uma única linha!!!)")
    print("-----------------------------------------------------------\n")

    while True:
        letra = input("Digite a letra: ").strip()
        
        if letra == "":
            print("\nSaindo do programa...")
            break

        genero = classificar_letra(letra)
        print(f"🎵 Gênero previsto: {genero}\n")
