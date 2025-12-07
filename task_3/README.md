# 🔍 String Search Algorithm Performance Benchmark

This folder contains implementations and performance comparisons for three classic string searching algorithms: **Boyer-Moore (BM)**, **Knuth-Morris-Pratt (KMP)**, and **Rabin-Karp (RK)**.

The goal of this benchmark is to determine the fastest algorithm based on two key scenarios: searching for a pattern that exists near the beginning of the text, and searching for a pattern that does not exist at all (forcing a full scan of the text).

---

## 🚀 Performance Summary

The tests were run against two articles of different lengths using `timeit` (5 repeats, 1000 executions per repeat). The results below represent the **minimum average time per execution** in seconds, which reflects the intrinsic speed of the algorithm with minimal system overhead.

### Article 1 (Length: 12644 chars)

| Algorithm | Existing Pattern ('жадібний алгоритм') | Non-Existing Pattern ('штучний інтелект') |
| :--- | :---: | :---: |
| **Boyer-Moore** | 0.000467 s | **0.000541 s** |
| **KMP** | **0.000107 s** | 0.002960 s |
| **Rabin-Karp** | 0.000280 s | 0.007799 s |

***

### Article 2 (Length: 17591 chars)

| Algorithm | Existing Pattern ('рекомендаційної системи') | Non-Existing Pattern ('квантові обчислення') |
| :--- | :---: | :---: |
| **Boyer-Moore** | 0.000513 s | **0.000630 s** |
| **KMP** | **0.000025 s** | 0.004607 s |
| **Rabin-Karp** | 0.000050 s | 0.008156 s |

---

## 🥇 Fastest Algorithm per Text and Scenario

| Text | Scenario | Fastest Algorithm | Time (s) |
| :--- | :--- | :--- | :---: |
| **Article 1** | Pattern Found | **KMP** | 0.000107 |
| **Article 1** | Pattern Not Found | **Boyer-Moore** | 0.000541 |
| **Article 2** | Pattern Found | **KMP** | 0.000025 |
| **Article 2** | Pattern Not Found | **Boyer-Moore** | 0.000630 |

---

## 📊 Conclusion and Performance Insights

The benchmark results clearly illustrate the strengths and weaknesses of each algorithm, consistent with theoretical Big O analysis.

### 1. Analysis per Text

#### **Article 1 (12644 chars)**
* **KMP** was significantly faster when the pattern existed, likely due to its minimal startup overhead and efficient forward movement when the match is found near the start.
* **Boyer-Moore** dominated the non-existing pattern search, completing the full text scan nearly **5.5 times faster** than KMP and **14.4 times faster** than Rabin-Karp.

#### **Article 2 (17591 chars)**
* The gap between algorithms was even more pronounced. **KMP** achieved the fastest time overall ($0.000025$ s) when the pattern was found, suggesting it was located almost immediately.
* In the full scan scenario, **Boyer-Moore** maintained its significant speed advantage, showing its scalability and efficiency when needing to process the entire text.

### 2. General Conclusions on Algorithm Speed

| Algorithm       | Strengths                                                                                                                                                                          | Weaknesses                                                                                                                                              | Overall Performance                                                                                                                               |
|:----------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------|
| **Boyer-Moore** | Achieves **linear performance $O(N)$ on average**, but its shift heuristics allow for **sublinear time $O(N/M)$ in the best-case/practical scenarios** (as seen in our benchmark). | Slower pre-processing than KMP. Vulnerable to $O(N \cdot M)$ worst-case complexity (though rare).                                                       | **Fastest for full text scanning (Non-Existing Pattern)** due to large, practical jumps. Best choice for general-purpose searches in large texts. |
| **KMP**         | Guarantees $\mathbf{O(N+M)}$ linear time complexity in **all cases** (best, average, and worst). Minimal pre-processing overhead. No backtracking.                                 | Has to check virtually every character position.                                                                                                        | **Fastest when the pattern is found near the beginning (Existing Pattern)**. Reliable for predictable time performance.                           |
| **Rabin-Karp**  | Simple implementation using rolling hash.                                                                                                                                          | Slowest in the non-existing pattern scenario, as it still calculates a hash for every window. Vulnerable to hash collisions (though not observed here). | **Slowest overall for a full scan**. Best suited for multi-pattern searches where the hash table can be reused.                                   |

---

**Summary:** The most effective algorithm depends on the use case. **Boyer-Moore** is the clear winner for **throughput** (processing the largest amount of text quickly), while **KMP** is the most efficient for **early detection** in best-case scenarios.