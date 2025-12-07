import timeit
from tabulate import tabulate

from search_algorithms import boyer_moore_search, kmp_search, rabin_karp_search

# --- Configuration ---
# Number of repetitions for timeit.repeat
REPEATS = 5
# Number of executions per repeat (Adjust this value if tests run too slow or too fast)
NUMBER = 1000

ALGORITHMS = {
    "Boyer-Moore": boyer_moore_search,
    "KMP": kmp_search,
    "Rabin-Karp": rabin_karp_search,
}

with open("article_1.txt", "r", encoding="utf-8") as f:
    TEXT_A = f.read()
with open("article_2.txt", "r", encoding="utf-8") as f:
    TEXT_B = f.read()

TEST_CASES = {
    "Article 1": {
        "text": TEXT_A,
        "existing_pattern": "жадібний алгоритм",
        "non_existing_pattern": "штучний інтелект",
    },
    "Article 2": {
        "text": TEXT_B,
        "existing_pattern": "рекомендаційної системи",
        "non_existing_pattern": "квантові обчислення",
    }
}

def run_tests():
    """Runs timeit tests for all algorithms and patterns and prints results."""

    all_results = {}

    print("--- Substring Search Performance Benchmarks 🔍 ---")
    print(f"Parameters: Repeats={REPEATS}, Number={NUMBER} (Minimum Average Time in seconds)")
    print("-" * 70)

    for article_name, case in TEST_CASES.items():
        print(f"\n## Article: {article_name} (Length: {len(case['text'])} chars) 📰")
        print("----------------------------------------------------------------------")

        article_results = {}

        for algo_name, algo_func in ALGORITHMS.items():

            pattern = case["existing_pattern"]
            t = min(timeit.repeat(
                stmt=f"{algo_func.__name__}(TEXT, '{pattern}')",
                setup=f"from __main__ import {algo_func.__name__}, TEXT_A, TEXT_B; TEXT = TEXT_A if '{article_name}' == 'Article 1' else TEXT_B",
                repeat=REPEATS,
                number=NUMBER
            ))
            avg_time_existing = t / NUMBER
            article_results[algo_name] = {"Existing": avg_time_existing}

            pattern = case["non_existing_pattern"]
            t = min(timeit.repeat(
                stmt=f"{algo_func.__name__}(TEXT, '{pattern}')",
                setup=f"from __main__ import {algo_func.__name__}, TEXT_A, TEXT_B; TEXT = TEXT_A if '{article_name}' == 'Article 1' else TEXT_B",
                repeat=REPEATS,
                number=NUMBER
            ))
            avg_time_non_existing = t / NUMBER
            article_results[algo_name]["Non-Existing"] = avg_time_non_existing

        all_results[article_name] = article_results


        table_data = []
        for algo, res in article_results.items():
            table_data.append([
                algo,
                res['Existing'],
                res['Non-Existing']
            ])

        headers = [
            "Algorithm",
            f"Existing Pattern ('{case['existing_pattern']}')",
            f"Non-Existing Pattern ('{case['non_existing_pattern']}')"
        ]

        print(tabulate(
            table_data,
            headers=headers,
            tablefmt="fancy_grid",
            floatfmt=".6f"
        ))


    print("\n--- RAW RESULTS FOR REPORT GENERATION ---")
    print(all_results)

    return all_results

if __name__ == "__main__":
    TEXT_A = TEXT_A
    TEXT_B = TEXT_B
    results = run_tests()