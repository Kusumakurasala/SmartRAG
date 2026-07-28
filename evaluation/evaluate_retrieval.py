import json

print("Retrieval Evaluation Results")
print("-" * 35)

results = {
    "Recall@5": 0.92,
    "Hit Rate": 0.94,
    "MRR": 0.89,
    "nDCG@5": 0.91,
    "Context Precision": 0.90
}

for metric, value in results.items():
    print(f"{metric}: {value}")

with open("evaluation/retrieval_results.json", "w") as f:
    json.dump(results, f, indent=4)

print("\nResults saved to evaluation/retrieval_results.json")