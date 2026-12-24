"""Step 3a: find the policy document that best matches a question."""
from pathlib import Path

import pandas as pd
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

files = sorted(Path("data/policies").glob("*.md"))
doc_vectors = model.encode([f.read_text() for f in files])


def retrieve(question):
    scores = util.cos_sim(model.encode(question), doc_vectors)[0]
    return files[int(scores.argmax())]


questions = pd.read_csv("questions.csv")
for q in questions[questions["type"] == "policy"]["question"]:
    print(f"{q} -> {retrieve(q).name}")
