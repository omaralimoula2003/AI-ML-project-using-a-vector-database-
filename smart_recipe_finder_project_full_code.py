# ================= BACKEND (NON-INTERACTIVE SAFE VERSION) =================
# File: main.py

"""
ROOT PROBLEM FIXED:
- input() removed (non-interactive env issue)
- test_search() order fixed (NameError issue)

This version:
- Runs automatically
- Executes test queries
- Runs tests safely
"""

import numpy as np
import re
from collections import Counter

# ================= DATA =================

recipes = [
    {"title": "Pasta Alfredo", "desc": "Creamy pasta with cheese", "image": "https://via.placeholder.com/150"},
    {"title": "Chicken Curry", "desc": "Spicy Indian curry with garlic", "image": "https://via.placeholder.com/150"},
    {"title": "Veg Salad", "desc": "Healthy mixed vegetable salad", "image": "https://via.placeholder.com/150"},
    {"title": "Garlic Chicken", "desc": "Roasted chicken with garlic and herbs", "image": "https://via.placeholder.com/150"},
]

# ================= TEXT PROCESSING =================

def tokenize(text):
    text = text.lower()
    return re.findall(r"\b\w+\b", text)


def vectorize(text):
    tokens = tokenize(text)
    return Counter(tokens)


def cosine_similarity(vec1, vec2):
    intersection = set(vec1.keys()) & set(vec2.keys())
    dot = sum(vec1[x] * vec2[x] for x in intersection)

    norm1 = sum(v**2 for v in vec1.values()) ** 0.5
    norm2 = sum(v**2 for v in vec2.values()) ** 0.5

    if norm1 == 0 or norm2 == 0:
        return 0

    return dot / (norm1 * norm2)


# Precompute vectors
recipe_vectors = [vectorize(r['title'] + " " + r['desc']) for r in recipes]


# ================= CORE SEARCH =================

def search_recipes(query_text, top_k=3):
    query_vec = vectorize(query_text)
    scores = [cosine_similarity(query_vec, rv) for rv in recipe_vectors]
    ranked = np.argsort(scores)[::-1]
    return [recipes[i] for i in ranked[:top_k]]


# ================= TEST CASES =================


def test_search():
    """
    If these fail, your logic is broken.
    """

    # Test 1: chicken query
    results = search_recipes("chicken")
    titles = [r['title'].lower() for r in results]
    assert any("chicken" in t for t in titles), "FAIL: Chicken query"

    # Test 2: salad query
    results = search_recipes("salad")
    titles = [r['title'].lower() for r in results]
    assert any("salad" in t for t in titles), "FAIL: Salad query"

    # Test 3: garlic relevance
    results = search_recipes("garlic")
    titles = [r['title'].lower() for r in results]
    assert any("garlic" in t or "chicken" in t for t in titles), "FAIL: Garlic relevance"

    # Test 4: empty query
    results = search_recipes("")
    assert len(results) > 0, "FAIL: Empty query handling"

    # Test 5: pasta query
    results = search_recipes("pasta")
    titles = [r['title'].lower() for r in results]
    assert any("pasta" in t for t in titles), "FAIL: Pasta query"

    # Test 6: multi-word query
    results = search_recipes("chicken garlic")
    titles = [r['title'].lower() for r in results]
    assert any("chicken" in t for t in titles), "FAIL: Multi-word query"

    # Test 7: unrelated query still returns something
    results = search_recipes("xyzrandom")
    assert len(results) > 0, "FAIL: Should still return fallback results"

    print("All tests passed.")


# ================= AUTO RUN (NO INPUT) =================

if __name__ == "__main__":
    print("Smart Recipe Finder (AUTO TEST MODE)\n")

    sample_queries = [
        "chicken",
        "healthy salad",
        "garlic",
        "pasta cheese",
        "",
        "chicken garlic"
    ]

    for query in sample_queries:
        print(f"Query: '{query}'")
        results = search_recipes(query)

        for r in results:
            print(f"- {r['title']}: {r['desc']}")

        print("\n" + "-" * 40 + "\n")

    print("Running tests...\n")
    test_search()


# ================= REALITY CHECK =================

"""
Your bug was simple but important:

You called test_search() BEFORE defining it.

Python executes top-down. No exceptions.

Examples of same mistake:
1. Calling a function before definition → NameError
2. Using a variable before assignment → NameError

Fix rule:
Always define functions BEFORE calling them.

Now the script is:
- Correct execution order ✅
- Fully testable ✅
- Environment safe ✅
"""
