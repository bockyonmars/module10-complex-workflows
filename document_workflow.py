"""
Module 10: Complex Workflows

A multi-step AI-style document workflow that:
1. Loads multiple documents.
2. Cleans and normalizes text.
3. Summarizes each document.
4. Analyzes sentiment, risks, themes, and action items.
5. Exports a JSON file and a Markdown report.

This is dependency-free and uses lightweight NLP-style rules so it runs on any Mac.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List


BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "data" / "documents"
OUTPUT_DIR = BASE_DIR / "output"

POSITIVE_WORDS = {
    "easy", "positive", "like", "working", "available", "complete",
    "clear", "success", "improved", "useful"
}
NEGATIVE_WORDS = {
    "risk", "concern", "confusion", "incomplete", "could not", "issue",
    "missing", "delayed", "failed", "sensitive"
}
ACTION_PATTERNS = [
    r"\bshould\b",
    r"\bmust\b",
    r"\bneeds?\b",
    r"\baction\b",
    r"\bcomplete\b",
    r"\bupdate\b",
    r"\btest\b",
    r"\bpublish\b",
]
RISK_PATTERNS = [
    r"\brisk\b",
    r"\bconcern\b",
    r"\bincomplete\b",
    r"\bsensitive\b",
    r"\bconfusion\b",
    r"\bnot trained\b",
]


def load_documents(folder: Path = DOCS_DIR) -> List[Dict[str, str]]:
    documents = []
    for path in sorted(folder.glob("*.txt")):
        documents.append({
            "file_name": path.name,
            "title": path.stem.replace("_", " ").title(),
            "text": path.read_text(encoding="utf-8"),
        })

    if not documents:
        raise FileNotFoundError(f"No .txt documents found in {folder}")

    return documents


def clean_text(text: str) -> str:
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_sentences(text: str) -> List[str]:
    sentences = re.split(r"(?<=[.!?])\s+", clean_text(text))
    return [s.strip() for s in sentences if s.strip()]


def tokenize(text: str) -> List[str]:
    return re.findall(r"[a-zA-Z]{3,}", text.lower())


def summarize(text: str, max_sentences: int = 2) -> str:
    sentences = split_sentences(text)
    if len(sentences) <= max_sentences:
        return " ".join(sentences)

    words = tokenize(text)
    common_words = {
        "the", "and", "for", "that", "with", "this", "from", "are",
        "was", "were", "will", "can", "should", "must", "needs"
    }
    frequencies = Counter(w for w in words if w not in common_words)

    scored = []
    for index, sentence in enumerate(sentences):
        score = sum(frequencies.get(word, 0) for word in tokenize(sentence))
        scored.append((score, index, sentence))

    best = sorted(scored, reverse=True)[:max_sentences]
    best_in_order = [sentence for _, _, sentence in sorted(best, key=lambda item: item[1])]
    return " ".join(best_in_order)


def detect_sentiment(text: str) -> str:
    lower = text.lower()
    positive = sum(1 for word in POSITIVE_WORDS if word in lower)
    negative = sum(1 for word in NEGATIVE_WORDS if word in lower)

    if positive > negative:
        return "positive"
    if negative > positive:
        return "negative"
    return "neutral"


def extract_matching_sentences(text: str, patterns: List[str]) -> List[str]:
    matches = []
    for sentence in split_sentences(text):
        if any(re.search(pattern, sentence, re.I) for pattern in patterns):
            matches.append(sentence)
    return matches


def extract_themes(text: str, limit: int = 6) -> List[str]:
    stopwords = {
        "the", "and", "for", "that", "with", "this", "from", "are",
        "was", "were", "will", "can", "should", "must", "needs",
        "team", "users", "patients"
    }
    counts = Counter(w for w in tokenize(text) if w not in stopwords)
    return [word for word, _ in counts.most_common(limit)]


def analyze_document(document: Dict[str, str]) -> Dict:
    text = clean_text(document["text"])
    return {
        "file_name": document["file_name"],
        "title": document["title"],
        "word_count": len(tokenize(text)),
        "sentence_count": len(split_sentences(text)),
        "summary": summarize(text),
        "sentiment": detect_sentiment(text),
        "themes": extract_themes(text),
        "risks": extract_matching_sentences(text, RISK_PATTERNS),
        "action_items": extract_matching_sentences(text, ACTION_PATTERNS),
    }


def create_markdown_report(results: List[Dict]) -> str:
    lines = [
        "# Module 10 Workflow Report",
        "",
        "## Workflow Diagram",
        "",
        "```mermaid",
        "flowchart TD",
        "    A[Load text documents] --> B[Clean and normalize text]",
        "    B --> C[Summarize each document]",
        "    C --> D[Analyze sentiment and risk]",
        "    D --> E[Extract action items]",
        "    E --> F[Create JSON results]",
        "    F --> G[Create Markdown workflow report]",
        "```",
        "",
        "## Document Analysis Results",
        "",
    ]

    for result in results:
        lines.extend([
            f"### {result['title']}",
            "",
            f"- File: `{result['file_name']}`",
            f"- Word count: {result['word_count']}",
            f"- Sentence count: {result['sentence_count']}",
            f"- Sentiment: {result['sentiment']}",
            f"- Themes: {', '.join(result['themes'])}",
            "",
            "**Summary**",
            "",
            result["summary"],
            "",
            "**Risks**",
            "",
        ])

        if result["risks"]:
            for risk in result["risks"]:
                lines.append(f"- {risk}")
        else:
            lines.append("- No clear risks detected.")

        lines.extend(["", "**Action Items**", ""])

        if result["action_items"]:
            for action in result["action_items"]:
                lines.append(f"- {action}")
        else:
            lines.append("- No clear action items detected.")

        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def run_workflow() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    documents = load_documents()
    results = [analyze_document(doc) for doc in documents]

    json_path = OUTPUT_DIR / "analysis_results.json"
    report_path = OUTPUT_DIR / "workflow_report.md"

    json_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    report_path.write_text(create_markdown_report(results), encoding="utf-8")

    print(f"Processed {len(results)} documents.")
    print(f"Saved JSON results to: {json_path}")
    print(f"Saved workflow report to: {report_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Module 10 multi-step document workflow")
    parser.add_argument("--demo", action="store_true", help="Run the workflow demo")
    args = parser.parse_args()

    # Running without --demo still executes the workflow for convenience.
    run_workflow()


if __name__ == "__main__":
    main()
