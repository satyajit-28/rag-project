from pathlib import Path

from rag_pipeline import answer_question

QUESTIONS_FILE = "questions.txt"
RESULTS_FILE = "results.txt"


def read_questions(file_path):
    """
    Read questions from a text file.
    """

    file_path = Path(file_path)

    with open(file_path, "r", encoding="utf-8") as file:

        questions = [line.strip() for line in file if line.strip()]

    return questions


def save_result(file, question, answer):
    """
    Save question and answer to results file.
    """

    file.write("=" * 80 + "\n")
    file.write(f"Question:\n{question}\n\n")
    file.write(f"Answer:\n{answer}\n\n")


def run_batch_test():
    """
    Execute all questions from questions.txt.
    """

    questions = read_questions(QUESTIONS_FILE)

    print(f"\nTotal Questions Loaded: " f"{len(questions)}")

    with open(RESULTS_FILE, "w", encoding="utf-8") as result_file:

        for index, question in enumerate(
            questions,
            start=1,
        ):

            print("\n" + "=" * 80)
            print(f"Processing Question " f"{index}/{len(questions)}")

            print(f"\nQuestion: {question}")

            try:

                answer = answer_question(question)

                save_result(
                    result_file,
                    question,
                    answer,
                )

                print("✓ Completed")

            except Exception as error:

                error_message = f"Error: {error}"

                save_result(
                    result_file,
                    question,
                    error_message,
                )

                print(f"✗ Failed: {error}")

    print("\n" + "=" * 80)
    print("Batch Testing Completed")
    print(f"Results saved to " f"'{RESULTS_FILE}'")
    print("=" * 80)


if __name__ == "__main__":
    run_batch_test()
