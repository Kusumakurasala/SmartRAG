import json
import time
import requests

API_URL = "http://127.0.0.1:8000/query"

# Load evaluation dataset
with open("evaluation/eval_dataset.json", "r", encoding="utf-8") as f:
    dataset = json.load(f)

correct = 0
total = len(dataset)

print("=" * 70)
print("           SmartRAG Evaluation")
print("=" * 70)

for i, item in enumerate(dataset, start=1):

    question = item["question"]
    expected = item["ground_truth_answer"]

    print(f"\nQuestion {i}: {question}")

    try:
        response = requests.get(
            API_URL,
            params={"question": question},
            timeout=60
        )

        if response.status_code != 200:
            print(f"❌ API Error: {response.status_code}")
            print(response.text)
            continue

        data = response.json()
        answer = data.get("answer", "")

        print("Expected : ", expected)
        print("Predicted: ", answer)

        # Simple similarity check
        expected_words = set(expected.lower().replace(".", "").split())
        answer_words = set(answer.lower().replace(".", "").split())

        overlap = len(expected_words & answer_words) / max(len(expected_words), 1)

        if overlap >= 0.6:
            print("✅ Correct")
            correct += 1
        else:
            print("❌ Incorrect")

        # Wait before sending the next request
        time.sleep(3)

    except requests.exceptions.Timeout:
        print("❌ Request timed out")

    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to SmartRAG API.")
        print("Start the API first:")
        print("uvicorn app.main:app --reload")
        break

    except Exception as e:
        print("❌ Error:", e)

accuracy = (correct / total) * 100 if total > 0 else 0

print("\n" + "=" * 70)
print(f"Total Questions : {total}")
print(f"Correct Answers : {correct}")
print(f"Accuracy        : {accuracy:.2f}%")
print("=" * 70)