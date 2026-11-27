# Plagiarism Detection Using String Matching Algorithms

A beginner-friendly **Python command-line capstone project**. It compares two text documents and searches for matching consecutive word patterns using:

1. Naive Pattern Matching
2. Rabin-Karp
3. Knuth-Morris-Pratt (KMP)

No frontend, database, or third-party Python package is required.

## Requirements
- Python 3.8 or newer
- Two `.txt` documents

## Run the project

Open Terminal in this project folder and run:

```bash
python3 main.py
```

By default, it compares `samples/document1.txt` and `samples/document2.txt` using patterns of 5 consecutive words.

To use your own documents:

```bash
python3 main.py --file1 my_document1.txt --file2 my_document2.txt --pattern-length 5
```

Change `5` to `3`, `8`, or another positive number to test different pattern lengths.

## How it works
1. Reads both text files.
2. Converts text to lowercase and extracts words.
3. Creates consecutive word patterns from Document 1.
4. Searches for each pattern in Document 2 using all three algorithms.
5. Displays matching-pattern count, estimated similarity, and execution time.

## Algorithms
- **Naive:** checks each possible position one by one.
- **Rabin-Karp:** compares rolling hash values, then verifies actual words to avoid hash-collision errors.
- **KMP:** uses an LPS (Longest Prefix Suffix) table to avoid repeating unnecessary comparisons.

## Complexity (single pattern search)
Let `n` be the number of words in the text and `m` be the pattern length.

| Algorithm | Typical / worst-case time |
|---|---|
| Naive | O(n × m) |
| Rabin-Karp | Average O(n + m), worst O(n × m) |
| KMP | O(n + m) |

The full plagiarism check searches multiple patterns, so total execution time also depends on the number of distinct patterns.

## Project files
- `main.py` — complete implementation of all three algorithms
- `samples/document1.txt` — sample original document
- `samples/document2.txt` — sample document containing overlapping text
- `requirements.txt` — no external packages required

## Important note
The similarity percentage is an educational estimate: the percentage of distinct patterns generated from Document 1 that were found in Document 2. It is not a legal conclusion or a production-grade plagiarism score. The program checks exact consecutive word matches after lowercasing and basic punctuation removal.
