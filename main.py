import argparse
import re
from collections import Counter
from pathlib import Path


def analyze_text(text: str) -> dict:
    # Подсчет символов включает пробелы и переводы строк.
    char_count = len(text)

    # Извлекаем слова с помощью Unicode-совместимого регулярного выражения.
    words = re.findall(r"[\w']+", text, flags=re.UNICODE)
    normalized_words = [word.lower() for word in words if any(ch.isalnum() for ch in word)]
    word_count = len(normalized_words)

    # Разбиваем предложения по конечной пунктуации.
    stripped_text = text.strip()
    if stripped_text:
        sentences = re.split(r"(?<=[.!?])\s+", stripped_text)
        sentence_count = len([s for s in sentences if s.strip()])
    else:
        sentence_count = 0

    top_words = Counter(normalized_words).most_common(10)

    return {
        "characters": char_count,
        "words": word_count,
        "sentences": sentence_count,
        "top_words": top_words,
    }


def build_report(analysis: dict) -> str:
    lines = [
        f"Characters: {analysis['characters']}",
        f"Words: {analysis['words']}",
        f"Sentences: {analysis['sentences']}",
        "Top 10 words:",
    ]

    for word, count in analysis["top_words"]:
        lines.append(f"- {word}: {count}")

    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Analyze text from a .txt file")
    parser.add_argument(
        "file",
        nargs="?",
        default="input.txt",
        help="Input .txt file name рядом с main.py (по умолчанию: input.txt)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    # Всегда читаем файл, который лежит рядом с main.py.
    base_dir = Path(__file__).resolve().parent
    input_path = base_dir / args.file

    if not input_path.is_file():
        raise SystemExit(f"File not found: {input_path}")

    text = input_path.read_text(encoding="utf-8")
    analysis = analyze_text(text)
    report = build_report(analysis)

    report_path = base_dir / "report.txt"
    report_path.write_text(report, encoding="utf-8")
    print(f"Report saved to {report_path.resolve()}")


if __name__ == "__main__":
    main()
