from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(query_vector, doc_vectors):
    return cosine_similarity(query_vector, doc_vectors)[0]
