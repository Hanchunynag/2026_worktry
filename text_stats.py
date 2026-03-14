import argparse
import json
import logging
import sys
from pathlib import Path


logger = logging.getLogger("text_stats")


def setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="读取文本文件并输出基础统计信息。"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="输入文件路径",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="输出格式，可选 text 或 json，默认 text",
    )
    return parser


def read_text_file(file_path: Path) -> str:
    if not file_path.exists():
        raise FileNotFoundError(f"文件不存在: {file_path}")

    if not file_path.is_file():
        raise FileNotFoundError(f"输入路径不是文件: {file_path}")

    logger.info("正在读取文件: %s", file_path)
    return file_path.read_text(encoding="utf-8")


def count_non_empty_lines(lines: list[str]) -> int:
    return sum(1 for line in lines if line.strip())


def calculate_text_statistics(text: str) -> dict[str, int]:
    lines = text.splitlines()
    words = text.split()

    return {
        "line_count": len(lines),
        "character_count": len(text),
        "word_count": len(words),
        "non_empty_line_count": count_non_empty_lines(lines),
    }


def format_text_output(file_path: Path, statistics: dict[str, int]) -> str:
    return "\n".join(
        [
            "文本统计结果",
            f"文件路径: {file_path}",
            f"行数: {statistics['line_count']}",
            f"字符数: {statistics['character_count']}",
            f"单词数: {statistics['word_count']}",
            f"非空行数: {statistics['non_empty_line_count']}",
        ]
    )


def main() -> int:
    setup_logging()
    parser = build_parser()
    args = parser.parse_args()
    file_path = Path(args.input)

    try:
        text = read_text_file(file_path)
        statistics = calculate_text_statistics(text)

        if args.format == "json":
            output = json.dumps(statistics, ensure_ascii=False, indent=2)
        else:
            output = format_text_output(file_path, statistics)

        print(output)
        return 0
    except FileNotFoundError as error:
        logger.error("%s", error)
        return 1
    except UnicodeDecodeError:
        logger.error("文件不是 UTF-8 编码，当前脚本按 UTF-8 读取。")
        return 1
    except Exception as error:
        logger.exception("处理文件时发生未预期错误: %s", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
