"""
Plagiarism Detection Using String Matching Algorithms
Run:
    python main.py
    python main.py --file1 samples/document1.txt --file2 samples/document2.txt --pattern-length 5
"""
import argparse
import re
import time
from pathlib import Path

def read_document(path):
    return Path(path).read_text(encoding="utf-8")

def tokenize(text):
    return re.findall(r"\b[\w']+\b", text.lower())

# 1. Naive Pattern Matching
def naive_search(text, pattern):
    if not pattern or len(pattern) > len(text):
        return []
    positions = []
    for i in range(len(text) - len(pattern) + 1):
        if text[i:i + len(pattern)] == pattern:
            positions.append(i)
    return positions

# 2. Rabin-Karp Pattern Matching
def rabin_karp_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return []
    base, mod = 257, 1_000_000_007
    power = pow(base, m - 1, mod)

    def token_value(token):
        # Stable hash independent of Python's randomized hash().
        value = 0
        for ch in token:
            value = (value * 31 + ord(ch)) % mod
        return value + 1

    pattern_values = [token_value(x) for x in pattern]
    text_values = [token_value(x) for x in text]

    pattern_hash = 0
    window_hash = 0
    for i in range(m):
        pattern_hash = (pattern_hash * base + pattern_values[i]) % mod
        window_hash = (window_hash * base + text_values[i]) % mod

    positions = []
    for start in range(n - m + 1):
        if pattern_hash == window_hash and text[start:start + m] == pattern:
            positions.append(start)
        if start < n - m:
            window_hash = (window_hash - text_values[start] * power) % mod
            window_hash = (window_hash * base + text_values[start + m]) % mod
    return positions

# 3. Knuth-Morris-Pratt (KMP)
def build_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps

def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return []
    lps = build_lps(pattern)
    positions = []
    i = j = 0
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == m:
                positions.append(i - j)
                j = lps[j - 1]
        elif j:
            j = lps[j - 1]
        else:
            i += 1
    return positions

ALGORITHMS = [
    ("Naive", naive_search),
    ("Rabin-Karp", rabin_karp_search),
    ("KMP", kmp_search),
]

def plagiarism_check(doc1, doc2, pattern_length):
    """Search each distinct word-pattern from document 1 inside document 2."""
    patterns = list(dict.fromkeys(
        tuple(doc1[i:i + pattern_length])
        for i in range(max(0, len(doc1) - pattern_length + 1))
    ))
    if not patterns:
        raise ValueError("Document 1 is too short for this pattern length.")

    results = []
    for name, search_function in ALGORITHMS:
        start = time.perf_counter()
        matched_patterns = []
        total_occurrences = 0
        for pattern in patterns:
            found = search_function(doc2, list(pattern))
            if found:
                matched_patterns.append(pattern)
                total_occurrences += len(found)
        elapsed = time.perf_counter() - start
        similarity = (len(matched_patterns) / len(patterns)) * 100
        results.append({
            "name": name,
            "time": elapsed,
            "matched": len(matched_patterns),
            "occurrences": total_occurrences,
            "total": len(patterns),
            "similarity": similarity,
        })
    return results

def print_report(path1, path2, words1, words2, pattern_length, results):
    print("\n" + "=" * 68)
    print("             PLAGIARISM DETECTION REPORT")
    print("=" * 68)
    print(f"Document 1 : {path1} ({len(words1)} words)")
    print(f"Document 2 : {path2} ({len(words2)} words)")
    print(f"Pattern length: {pattern_length} words")
    print("-" * 68)
    print(f"{'Algorithm':<16}{'Time (sec)':>13}{'Matches':>12}{'Similarity':>15}")
    print("-" * 68)
    for item in results:
        print(f"{item['name']:<16}{item['time']:>13.6f}{item['matched']:>12}{item['similarity']:>14.2f}%")
    print("-" * 68)
    print("Note: Similarity is the percentage of distinct patterns from")
    print("Document 1 that were found in Document 2. It is an educational")
    print("estimate, not a legal or industry-standard plagiarism score.")
    print("=" * 68)

def main():
    parser = argparse.ArgumentParser(description="Compare three string matching algorithms.")
    parser.add_argument("--file1", default="samples/document1.txt")
    parser.add_argument("--file2", default="samples/document2.txt")
    parser.add_argument("--pattern-length", type=int, default=5,
                        help="Number of consecutive words in each pattern (default: 5)")
    args = parser.parse_args()

    if args.pattern_length < 1:
        parser.error("--pattern-length must be at least 1")
    try:
        text1, text2 = read_document(args.file1), read_document(args.file2)
        words1, words2 = tokenize(text1), tokenize(text2)
        if not words1 or not words2:
            raise ValueError("Both documents must contain some text.")
        results = plagiarism_check(words1, words2, args.pattern_length)
        print_report(args.file1, args.file2, words1, words2, args.pattern_length, results)
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
