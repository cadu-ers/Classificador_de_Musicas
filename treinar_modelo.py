import pandas as pd
import joblib
import os

from utils.preprocessamento import limpar_texto
from utils.definir_rotulo import detect_label_column
from utils.split_data import split_dataset
from utils.vectorizer import create_vectorizer, vectorize
from utils.treinar_modelo_utils import train_model
from utils.avaliar_modelo import evaluate_model

# 1. carregar dataset
df = pd.read_excel("musicas.xlsx")
print("Colunas encontradas:", df.columns)

# 2. corrigir valores nulos
df["musica"] = df["musica"].fillna("")

# 3. criar coluna limpa
df["letra_limpa"] = df["musica"].apply(limpar_texto)

# 4. detectar coluna de rótulo
label_col = detect_label_column(df)

# 5. split
X_train, X_test, y_train, y_test = split_dataset(df, label_col=label_col)

# 6. vetorizar
vet = create_vectorizer()
X_train_vec, X_test_vec = vectorize(vet, X_train, X_test)

# 7. treinar modelo
clf = train_model(X_train_vec, y_train)

# 8. avaliar
evaluate_model(clf, X_test_vec, y_test)

print("Pipeline finalizado com sucesso!")

# 9. salvar modelo e vetorizador
os.makedirs("models", exist_ok=True)
joblib.dump(clf, "models/modelo_nb.joblib")
joblib.dump(vet, "models/vetorizador.joblib")

print("Arquivos salvos na pasta /models:")
print("- models/modelo_nb.joblib")
print("- models/vetorizador.joblib")