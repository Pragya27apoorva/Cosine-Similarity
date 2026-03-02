from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer()

def vectorize(corpus):
    vectors = vectorizer.fit_transform(corpus)
    return vectors, vectorizer
