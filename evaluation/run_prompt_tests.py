import json
import pandas as pd
from context.retriever import retrieve_relevant_chunks
from context.vector_store import load_vector_store
from context.context_builder import build_context
from prompts.prompt_v1 import create_prompt as create_prompt_v1
from prompts.prompt_v2 import create_prompt as create_prompt_v2
from prompts.prompt_v3 import create_prompt as create_prompt_v3
from llm.gemini import generate_answer

# Path to the saved FAISS vector store
INDEX_PATH = "vector_store/index.faiss"

# Path to the saved chunks and metadata
CHUNKS_PATH = "vector_store/chunks.json"

# Path to the test questions
QUESTIONS_PATH = "evaluation/test_questions.csv"

# Path where evaluation results will be saved
RESULTS_PATH = "evaluation/prompt_test_results.csv"


def load_test_questions() -> pd.DataFrame:
    """
    Load the test questions from the CSV file.
    """
    # Reading the questions into a DataFrame
    return pd.read_csv(QUESTIONS_PATH)

def load_chunks(file_path: str) -> list[dict]:
    """
    Load the saved chunks and metadata from JSON.
    """
    # Opening the saved chunks file
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)

def load_existing_results() -> pd.DataFrame:
    """
    Load previously generated results so the evaluation
    can continue from where it stopped.
    """
    try:
        return pd.read_csv(RESULTS_PATH)
    except FileNotFoundError:
        return pd.DataFrame(
            columns=[
                "test_id",
                "category",
                "question",
                "prompt_version",
                "answer",
            ]
        )

def save_results(results: list[dict]):
    """
    Save generated results to CSV.
    """

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        RESULTS_PATH,
        index=False,
        encoding="utf-8",
    )

def run_prompt_tests():
    """
    Run all test questions against Prompt V1, V2, and V3.

    Previously completed tests are skipped so the evaluation can safely resume after an API interruption.
    """

    # Loading the saved FAISS index
    index = load_vector_store(INDEX_PATH)

    # Loading the saved chunks and metadata
    chunks = load_chunks(CHUNKS_PATH)

    # Loading the test questions
    questions_df = load_test_questions()

    # Loading the results that were already generated
    existing_results_df = load_existing_results()

    # Converting the existing results into dictionaries
    results = existing_results_df.to_dict("records")

    # Creating a set of completed prompt combinations
    completed = set(
        zip(
            existing_results_df["test_id"],
            existing_results_df["prompt_version"],
        )
    )
    print(f"Previously completed evaluations: {len(completed)}")

    # Processing every test question
    for _, row in questions_df.iterrows():

        test_id = row["test_id"]
        category = row["category"]
        question = row["question"]

        # Checking whether all three prompt versions are already done
        required_versions = {"V1", "V2", "V3"}
        completed_versions = {
            version
            for q_id, version in completed
            if q_id == test_id
        }

        if required_versions.issubset(completed_versions):
            print(f"\nSkipping {test_id} - already completed.")
            continue

        print(f"\nProcessing {test_id}: {question}")

        # Retrieving the same candidates for all three prompts
        candidates = retrieve_relevant_chunks(
            question,
            index,
            chunks,
            top_k=5,
        )

        # Building the same context for all prompt versions
        context = build_context(candidates)

        # Creating the three prompt versions
        prompts = {
            "V1": create_prompt_v1(question, context),
            "V2": create_prompt_v2(question, context),
            "V3": create_prompt_v3(question, context),
        }

        # Running each prompt version
        for prompt_version, prompt in prompts.items():

            # Skipping combinations that were already completed
            if (test_id, prompt_version) in completed:
                print(
                    f"  Skipping Prompt {prompt_version} "
                    f"- already completed."
                )
                continue

            print(f"  Running Prompt {prompt_version}...")

            try:
                # Generates the answer
                answer = generate_answer(prompt)

                # Saves the result immediately
                result = {
                    "test_id": test_id,
                    "category": category,
                    "question": question,
                    "prompt_version": prompt_version,
                    "answer": answer,
                }

                results.append(result)

                # Marks this evaluation as completed
                completed.add((test_id, prompt_version))

                # Saving immediately so nothing is lost
                save_results(results)

                print(f"  Prompt {prompt_version} completed.")
            except Exception as error:
                error_text = str(error)

                print(
                    f"  Prompt {prompt_version} failed: "
                    f"{error_text}"
                )

                # If Gemini reports a quota error, wait before continuing.
                if "429" in error_text or "RESOURCE_EXHAUSTED" in error_text:

                    print(
                        "  Gemini quota reached. "
                        "Evaluation stopped safely."
                    )
                    save_results(results)
                    return

                else:
                    save_results(results)
                    print(
                        "  Unexpected error encountered. "
                        "Stopping evaluation safely."
                    )
                    return

    print("\nPrompt testing completed.")
    print(f"Total test questions: {len(questions_df)}")
    print(f"Total responses generated: {len(results)}")
    print(f"Results saved to: {RESULTS_PATH}")

if __name__ == "__main__":
    run_prompt_tests()