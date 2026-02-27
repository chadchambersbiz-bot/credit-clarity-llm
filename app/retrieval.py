import json
import numpy as np
import faiss
from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

class PolicyRetriever:
    def __init__(self, policy_path="data/underwriting_policies.json"):
        with open(policy_path, "r") as f:
            self.policies = json.load(f)

        self.embeddings = []
        self.index = None
        self._build_index()

    def _embed(self, text):
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return np.array(response.data[0].embedding, dtype="float32")

    def _build_index(self):
        for policy in self.policies:
            emb = self._embed(policy["text"])
            self.embeddings.append(emb)

        dim = len(self.embeddings[0])
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(self.embeddings))

    def retrieve(self, query, top_k=3):
        query_emb = self._embed(query)
        distances, indices = self.index.search(
            np.array([query_emb]), top_k
        )
        return [self.policies[i] for i in indices[0]]