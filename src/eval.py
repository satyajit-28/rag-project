import time
import csv
from rag_pipeline import answer_question

TEST_QUESTIONS = [
    # ========================
    # Single Document Questions
    # ========================
    "What is AI RMF?",
    "Who developed the AI RMF framework?",
    "What is the purpose of AI RMF?",
    "What are the key functions of AI RMF?",
    "What is the objective of the NIST Cybersecurity Framework?",
    "What governance principles are discussed in the documents?",
    "What is risk management?",
    "What compliance requirements are mentioned?",
    "What cybersecurity controls are discussed?",
    "What regulatory guidelines are described?",
    # ========================
    # Multi-Document Questions
    # ========================
    "How are governance and risk management related?",
    "Compare AI risk management and cybersecurity risk management.",
    "What common themes are shared across the provided documents?",
    "How do the documents recommend managing organisational risks?",
    "What similarities exist between the AI RMF and cybersecurity framework?",
    # ========================
    # Unanswerable Trap Questions
    # ========================
    "Who won the FIFA World Cup 2022?",
    "What is today's weather in Mumbai?",
    "Who is the President of the United States?",
    "What is the current price of Bitcoin?",
    "Who won the IPL 2026 season?",
]


def run_evaluation():

    results = []

    print("\n" + "=" * 80)
    print("STARTING RAG EVALUATION")
    print("=" * 80)

    for index, question in enumerate(TEST_QUESTIONS, start=1):

        print(f"\n[{index}/{len(TEST_QUESTIONS)}]")
        print(f"Question: {question}")

        start_time = time.perf_counter()

        try:

            answer = answer_question(question)

            latency = round(time.perf_counter() - start_time, 2)

            refused = (
                "cannot answer this based on the provided documents" in answer.lower()
            )

            status = "REFUSED" if refused else "ANSWERED"

            print(f"Status  : {status}")
            print(f"Latency : {latency} sec")

            results.append(
                {
                    "question": question,
                    "status": status,
                    "latency_seconds": latency,
                    "answer": answer,
                }
            )

        except Exception as error:

            latency = round(time.perf_counter() - start_time, 2)

            print(f"ERROR: {error}")

            results.append(
                {
                    "question": question,
                    "status": "ERROR",
                    "latency_seconds": latency,
                    "answer": str(error),
                }
            )

    save_results(results)

    print("\n")
    print("=" * 80)
    print("EVALUATION COMPLETED")
    print("Results saved to evaluation_results.csv")
    print("=" * 80)


def save_results(results):

    with open("evaluation_results.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file, fieldnames=["question", "status", "latency_seconds", "answer"]
        )

        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    run_evaluation()
