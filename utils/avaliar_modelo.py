from sklearn.metrics import classification_report, accuracy_score, f1_score

def evaluate_model(clf, X_test_vec, y_test):
    preds = clf.predict(X_test_vec)
    
    print("Accuracy:", accuracy_score(y_test, preds))
    print("F1 macro:", f1_score(y_test, preds, average='macro'))
    print(classification_report(y_test, preds))

    return preds