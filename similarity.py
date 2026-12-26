from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def find_similar_issues(new_text: str, existing_issues: list[dict], threshold: float = 0.35, top_k: int = 3):
    if not existing_issues or not new_text.strip():
        return []

    corpus = [f"{item['title']} {item['description']}" for item in existing_issues]
    corpus.append(new_text)

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(corpus)
    similarities = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1]).flatten()

    results = []
    for idx, score in enumerate(similarities):
        if score >= threshold:
            results.append({
                "id": existing_issues[idx]["id"],
                "title": existing_issues[idx]["title"],
                "similarity_score": round(float(score) * 100, 1)
            })

    results.sort(key=lambda x: x["similarity_score"], reverse=True)
    return results[:top_k]