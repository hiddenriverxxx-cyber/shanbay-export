"""把扇贝导出的 shanbay_words.json 整理成 CSV（Excel / Numbers / Anki 都能打开）。

用法：
    python3 shanbay_to_csv.py shanbay_words.json
    python3 shanbay_to_csv.py shanbay_words.json -o my_words.csv

只用到 Python 标准库（需要 Python 3.9+），不需要安装任何东西。
"""
import argparse
import csv
import json
from pathlib import Path


def format_definitions(senses: list[dict]) -> str:
    """把多个释义合并成一行，同词性放一起，例如：n. 时期；阶段 | v. 上演"""
    by_pos: dict[str, list[str]] = {}
    for sense in senses:
        cn = (sense.get("definition_cn") or "").strip()
        if cn:
            by_pos.setdefault(sense.get("pos") or "", []).append(cn)
    return " | ".join(f"{pos} {'；'.join(defs)}".strip() for pos, defs in by_pos.items())


def convert(item: dict) -> dict:
    """把一条原始数据变成 CSV 的一行。想增删列，改这里的字典就行。"""
    vocab = item["vocab_with_senses"]
    return {
        "单词": vocab["word"],
        "美音": (vocab.get("sound") or {}).get("ipa_us") or "",
        "释义": format_definitions(vocab.get("senses") or []),
        "熟悉度": item.get("familiarity", ""),
        "不认识次数": item.get("unknown_count", 0),
        "开始学习": (item.get("created_at") or "")[:10],  # 只取日期部分
        "上次复习": (item.get("updated_at") or "")[:10],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="扇贝单词 JSON 转 CSV")
    parser.add_argument("source", type=Path, help="export_shanbay.js 导出的 JSON 文件")
    parser.add_argument("-o", "--output", type=Path, help="输出的 CSV 路径（默认与 JSON 同名）")
    args = parser.parse_args()

    items = json.loads(args.source.read_text(encoding="utf-8"))
    rows = [convert(item) for item in items]
    if not rows:
        raise SystemExit("JSON 里没有单词，请检查文件。")

    output = args.output or args.source.with_suffix(".csv")
    # utf-8-sig 带 BOM，Excel 打开中文才不会乱码
    with output.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"完成！共 {len(rows)} 个单词 → {output}")


if __name__ == "__main__":
    main()
