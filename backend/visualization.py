import matplotlib
matplotlib.use("Agg")  # Non-GUI backend (VERY IMPORTANT)

import matplotlib.pyplot as plt

def plot_similarity(scores):
    plt.figure(figsize=(6, 4))
    plt.bar(range(len(scores)), scores)
    plt.xlabel("Document Index")
    plt.ylabel("Cosine Similarity")
    plt.title("Cosine Similarity Scores")

    plt.tight_layout()
    plt.savefig("../frontend/similarity.png")
    plt.close()
