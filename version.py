import sys
import pkg_resources

def mostrar_versoes():
    print("=== VERSÕES DO PROJETO MUSIC CLASSIFIER ===\n")

    # Versão do Python
    print(f"Python: {sys.version.split()[0]}")

    # Bibliotecas principais
    pacotes = [
        "pandas",
        "scikit-learn",
        "nltk",
        "joblib",
        "numpy"
    ]

    for pacote in pacotes:
        try:
            versao = pkg_resources.get_distribution(pacote).version
            print(f"{pacote}: {versao}")
        except pkg_resources.DistributionNotFound:
            print(f"{pacote}: NÃO INSTALADO")

    print("\n==========================================")

if __name__ == "__main__":
    mostrar_versoes()