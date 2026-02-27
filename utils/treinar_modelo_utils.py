from sklearn.naive_bayes import MultinomialNB

def train_model(X_train_vec, y_train):
    clf = MultinomialNB()
    clf.fit(X_train_vec, y_train)
    return clf