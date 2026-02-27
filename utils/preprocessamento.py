import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer
from nltk.tokenize import word_tokenize

# garantir downloads
nltk.download("stopwords", quiet=True)
nltk.download("punkt", quiet=True)
nltk.download("rslp", quiet=True)

stopwords_pt = set(stopwords.words("portuguese"))
stemmer = RSLPStemmer()

def limpar_texto(texto):
    if not isinstance(texto, str):
        texto = str(texto)

    texto = texto.lower()
    texto = re.sub(r"[^a-záéíóúâêôãõç ]", " ", texto)
    return texto

def preprocessar_texto(texto, usar_stemmer=True):
    texto = limpar_texto(texto)

    tokens = word_tokenize(texto, language="portuguese")
    tokens = [t for t in tokens if t not in stopwords_pt and len(t) > 2]

    if usar_stemmer:
        tokens = [stemmer.stem(t) for t in tokens]

    return " ".join(tokens)