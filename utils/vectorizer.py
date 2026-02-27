from sklearn.feature_extraction.text import TfidfVectorizer

def create_vectorizer(max_features=5000):
    return TfidfVectorizer(max_features=max_features, ngram_range=(1, 2))

def vectorize(vet, X_train, X_test):
    X_train_vec = vet.fit_transform(X_train)
    X_test_vec = vet.transform(X_test)
    return X_train_vec, X_test_vec