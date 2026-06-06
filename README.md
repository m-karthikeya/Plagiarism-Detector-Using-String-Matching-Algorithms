# Plagiarism Detector Using String Matching Algorithms

## Project Overview

An industry-oriented text processing tool that detects plagiarized content between documents. This project implements advanced Data Structures and Algorithms (DSA) to efficiently search for duplicated strings, replacing naive O(N * M) searching with highly optimized algorithmic approaches. The backend engine is wrapped in a modern Streamlit web application that benchmarks the performance of each algorithm in real-time.

## Core DSA Concepts Used

* **Knuth-Morris-Pratt (KMP) Algorithm:** Uses a Longest Prefix Suffix (LPS) array to skip redundant character comparisons, optimizing search time to O(N + M).
* **Rabin-Karp Algorithm:** Utilizes a rolling hash function to find pattern matches in linear time by comparing hash values of text windows.
* **String Manipulation & Tokenization:** Employs sliding window concepts, regular expressions, and array preprocessing for text normalization.

## Visual Showcase

![Plagiarism Detection Engine UI](images/streamlit_dashboard.png)
*The interactive web application interface allowing users to upload source and suspect documents for automated text analysis.*

![Algorithm Performance Benchmark](images/algorithm_comparison_chart.png)
*Automated performance benchmarking chart comparing the execution time (in milliseconds) of Naive, KMP, and Rabin-Karp algorithms on the uploaded datasets.*

## Repository Structure

```text
Plagiarism-Detector-String-Matching/
├── .gitignore
├── README.md
├── app.py
├── requirements.txt
├── documents/
│   ├── source.txt
│   └── suspect.txt
├── images/
│   ├── algorithm_comparison_chart.png
│   └── streamlit_dashboard.png
└── src/
    ├── __init__.py
    ├── algorithms.py
    ├── detector.py
    └── preprocessor.py

```

## Setup and Execution

**1. Clone the repository**

```bash
git clone https://github.com/m-karthikeya/Plagiarism-Detector-String-Matching.git
cd Plagiarism-Detector-String-Matching

```

**2. Create and activate a virtual environment (Recommended)**

```bash
# Windows command prompt / PowerShell
python -m venv venv
venv\Scripts\activate

# Mac / Linux terminal
python3 -m venv venv
source venv/bin/activate

```

**3. Install dependencies**

```bash
pip install -r requirements.txt

```

**4. Run the application**

```bash
streamlit run app.py

```

## Technical Architecture

* **`src/preprocessor.py`**: Handles text normalization, formatting, and sentence tokenization to prepare raw text for algorithmic searching.
* **`src/algorithms.py`**: Contains the core logic and static mathematical implementations of the Naive, KMP, and Rabin-Karp matching algorithms.
* **`src/detector.py`**: The orchestration layer that handles file I/O, algorithm execution, and similarity score calculation.
* **`app.py`**: The Streamlit presentation layer that acts as the unified user interface, handles data state, and generates execution benchmarks.