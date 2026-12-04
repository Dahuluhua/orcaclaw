#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convenient loader for ORCA QA benchmark dataset.

支持读取:
- orca_qa_benchmark_v1.json
- orca_qa_benchmark_v1.jsonl
- orca_qa_benchmark_v1.csv

典型用途:
    from orca_qa_loader import OrcaQABenchmark

    ds = OrcaQABenchmark("orca_qa_benchmark_v1.json")
    print(ds.summary())

    # 查看所有类别
    print(ds.categories())

    # 按类别筛选
    uvvis_items = ds.filter(category="uvvis")

    # 随机抽 5 道题，并把分子替换成你自己的分子
    batch = ds.sample(n=5, molecule="Ibuprofen", seed=42)

    # 生成给模型的 prompt
    for x in batch:
        print(x["prompt"])

    # 查看某道题的评分标准
    item = ds.get("Q033")
    ds.pretty_print(item, show_orca=True)

    # 导出一批 prompt 到 jsonl
    ds.export_prompts(
        output_path="eval_prompts.jsonl",
        molecule="Curcumin",
        category="soc"
    )
"""

from __future__ import annotations

import csv
import json
import random
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Union


Item = Dict[str, Any]


class OrcaQABenchmark:
    """
    ORCA QA benchmark 便捷读取器。

    Parameters
    ----------
    path:
        数据集路径。可以是:
        - JSON 文件
        - JSONL 文件
        - CSV 文件
        - 包含 orca_qa_benchmark_v1.json 的目录
    """

    def __init__(self, path: Union[str, Path]):
        self.path = Path(path)
        self.metadata: Dict[str, Any] = {}
        self.global_rubric: Dict[str, Any] = {}
        self.items: List[Item] = []

        self._load(self.path)
        self._index = {item["id"]: item for item in self.items}

    # -------------------------
    # Loading
    # -------------------------

    def _load(self, path: Path) -> None:
        if path.is_dir():
            json_path = path / "orca_qa_benchmark_v1.json"
            jsonl_path = path / "orca_qa_benchmark_v1.jsonl"
            csv_path = path / "orca_qa_benchmark_v1.csv"

            if json_path.exists():
                path = json_path
            elif jsonl_path.exists():
                path = jsonl_path
            elif csv_path.exists():
                path = csv_path
            else:
                raise FileNotFoundError(
                    f"No benchmark file found in directory: {path}"
                )

        if not path.exists():
            raise FileNotFoundError(f"Dataset file not found: {path}")

        suffix = path.suffix.lower()

        if suffix == ".json":
            self._load_json(path)
        elif suffix == ".jsonl":
            self._load_jsonl(path)
        elif suffix == ".csv":
            self._load_csv(path)
        else:
            raise ValueError(
                f"Unsupported file type: {suffix}. Use .json, .jsonl, or .csv"
            )

    def _load_json(self, path: Path) -> None:
        data = json.loads(path.read_text(encoding="utf-8"))

        # 完整 JSON 格式
        if isinstance(data, dict) and "items" in data:
            self.metadata = data.get("metadata", {})
            self.global_rubric = data.get("global_rubric", {})
            self.items = data["items"]
        # 如果用户自己存的是 list
        elif isinstance(data, list):
            self.items = data
        else:
            raise ValueError("Invalid JSON dataset format.")

    def _load_jsonl(self, path: Path) -> None:
        self.items = []
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    self.items.append(json.loads(line))

    def _load_csv(self, path: Path) -> None:
        """
        CSV 是扁平格式，会尽力恢复为 item。
        如果想保留完整嵌套结构，推荐读取 JSON 或 JSONL。
        """
        self.items = []
        with path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                item = {
                    "id": row.get("id", ""),
                    "category": row.get("category", ""),
                    "difficulty": row.get("difficulty", ""),
                    "question_template": row.get("question_template", ""),
                    "example_molecule": row.get("example_molecule", ""),
                    "example_question": row.get("example_question", ""),
                    "assumptions": row.get("assumptions", ""),
                    "reference_workflow": self._split_pipe(row.get("reference_workflow", "")),
                    "reference_orca_input_or_pseudocode": row.get(
                        "reference_orca_input_or_pseudocode", ""
                    ),
                    "evaluation": {
                        "must_have": self._split_pipe(row.get("must_have", "")),
                        "nice_to_have": self._split_pipe(row.get("nice_to_have", "")),
                        "should_avoid": self._split_pipe(row.get("should_avoid", "")),
                    },
                }
                self.items.append(item)

    @staticmethod
    def _split_pipe(text: str) -> List[str]:
        return [x.strip() for x in text.split("|") if x.strip()]

    # -------------------------
    # Basic info
    # -------------------------

    def __len__(self) -> int:
        return len(self.items)

    def summary(self) -> Dict[str, Any]:
        by_category = {}
        by_difficulty = {}

        for item in self.items:
            by_category[item.get("category", "unknown")] = (
                by_category.get(item.get("category", "unknown"), 0) + 1
            )
            by_difficulty[item.get("difficulty", "unknown")] = (
                by_difficulty.get(item.get("difficulty", "unknown"), 0) + 1
            )

        return {
            "num_items": len(self.items),
            "num_categories": len(by_category),
            "by_category": dict(sorted(by_category.items())),
            "by_difficulty": dict(sorted(by_difficulty.items())),
            "metadata": self.metadata,
        }

    def categories(self) -> List[str]:
        return sorted({item.get("category", "") for item in self.items})

    def difficulties(self) -> List[str]:
        return sorted({item.get("difficulty", "") for item in self.items})

    def ids(self) -> List[str]:
        return [item["id"] for item in self.items]

    # -------------------------
    # Query/filter
    # -------------------------

    def get(self, item_id: str) -> Item:
        try:
            return self._index[item_id]
        except KeyError as e:
            raise KeyError(f"Item id not found: {item_id}") from e

    def filter(
        self,
        category: Optional[Union[str, Sequence[str]]] = None,
        difficulty: Optional[Union[str, Sequence[str]]] = None,
        keyword: Optional[str] = None,
        ids: Optional[Sequence[str]] = None,
    ) -> List[Item]:
        """
        按类别、难度、关键词、id 过滤题目。
        """
        results = self.items

        if ids is not None:
            id_set = set(ids)
            results = [x for x in results if x.get("id") in id_set]

        if category is not None:
            cats = {category} if isinstance(category, str) else set(category)
            results = [x for x in results if x.get("category") in cats]

        if difficulty is not None:
            diffs = {difficulty} if isinstance(difficulty, str) else set(difficulty)
            results = [x for x in results if x.get("difficulty") in diffs]

        if keyword:
            k = keyword.lower()
            results = [
                x
                for x in results
                if k in json.dumps(x, ensure_ascii=False).lower()
            ]

        return results

    def sample(
        self,
        n: int = 5,
        molecule: Optional[str] = None,
        category: Optional[Union[str, Sequence[str]]] = None,
        difficulty: Optional[Union[str, Sequence[str]]] = None,
        seed: Optional[int] = None,
        with_prompt: bool = True,
    ) -> List[Item]:
        """
        随机抽题。可以同时替换 molecule 并生成 prompt。
        """
        pool = self.filter(category=category, difficulty=difficulty)

        if not pool:
            return []

        rng = random.Random(seed)
        n = min(n, len(pool))
        selected = rng.sample(pool, n)

        if with_prompt:
            return [self.with_prompt(x, molecule=molecule) for x in selected]
        return selected

    # -------------------------
    # Prompt construction
    # -------------------------

    def render_question(self, item: Item, molecule: Optional[str] = None) -> str:
        """
        将 question_template 中的 {molecule} 替换成指定分子。
        若 molecule=None，则返回 example_question。
        """
        if molecule:
            return item["question_template"].replace("{molecule}", molecule)
        return item.get("example_question") or item["question_template"]

    def make_prompt(
        self,
        item: Item,
        molecule: Optional[str] = None,
        xyz_filename: Optional[str] = None,
        include_instruction: bool = True,
        include_assumptions: bool = True,
    ) -> str:
        """
        构造可直接发给模型的 prompt。
        """
        question = self.render_question(item, molecule=molecule)

        parts = []

        if include_instruction:
            parts.append(
                "你是计算化学助手。请根据问题生成合理的 ORCA 计算方案，"
                "包括必要的 ORCA 输入骨架、计算步骤、需要提取的输出量，以及注意事项。"
            )

        parts.append(f"问题：{question}")

        if xyz_filename:
            parts.append(f"XYZ 文件名：{xyz_filename}")

        if include_assumptions and item.get("assumptions"):
            parts.append(f"默认假设：{item['assumptions']}")

        return "\n\n".join(parts)

    def with_prompt(
        self,
        item: Item,
        molecule: Optional[str] = None,
        xyz_filename: Optional[str] = None,
    ) -> Item:
        """
        返回 item 的浅拷贝，并增加 prompt 字段。
        """
        new_item = dict(item)
        new_item["prompt"] = self.make_prompt(
            item,
            molecule=molecule,
            xyz_filename=xyz_filename,
        )
        new_item["rendered_question"] = self.render_question(
            item,
            molecule=molecule,
        )
        if molecule:
            new_item["target_molecule"] = molecule
        return new_item

    # -------------------------
    # Export
    # -------------------------

    def export_prompts(
        self,
        output_path: Union[str, Path],
        molecule: Optional[str] = None,
        category: Optional[Union[str, Sequence[str]]] = None,
        difficulty: Optional[Union[str, Sequence[str]]] = None,
        keyword: Optional[str] = None,
        n: Optional[int] = None,
        seed: Optional[int] = None,
        include_reference: bool = False,
    ) -> Path:
        """
        导出用于模型评测的 JSONL。

        include_reference=False:
            只导出 prompt 和基本信息，适合正式评测，避免泄露答案。

        include_reference=True:
            导出参考 workflow / ORCA 骨架 / 评分标准，适合 debug 或人工评测。
        """
        output_path = Path(output_path)
        items = self.filter(category=category, difficulty=difficulty, keyword=keyword)

        if n is not None:
            rng = random.Random(seed)
            items = rng.sample(items, min(n, len(items)))

        with output_path.open("w", encoding="utf-8") as f:
            for item in items:
                item_with_prompt = self.with_prompt(item, molecule=molecule)

                row = {
                    "id": item_with_prompt["id"],
                    "category": item_with_prompt.get("category"),
                    "difficulty": item_with_prompt.get("difficulty"),
                    "target_molecule": molecule or item_with_prompt.get("example_molecule"),
                    "prompt": item_with_prompt["prompt"],
                }

                if include_reference:
                    row["reference_workflow"] = item.get("reference_workflow", [])
                    row["reference_orca_input_or_pseudocode"] = item.get(
                        "reference_orca_input_or_pseudocode", ""
                    )
                    row["evaluation"] = item.get("evaluation", {})

                f.write(json.dumps(row, ensure_ascii=False) + "\n")

        return output_path

    def export_subset(
        self,
        output_path: Union[str, Path],
        category: Optional[Union[str, Sequence[str]]] = None,
        difficulty: Optional[Union[str, Sequence[str]]] = None,
        keyword: Optional[str] = None,
        n: Optional[int] = None,
        seed: Optional[int] = None,
    ) -> Path:
        """
        导出原始 item 子集，保留参考答案和评分标准。
        """
        output_path = Path(output_path)
        items = self.filter(category=category, difficulty=difficulty, keyword=keyword)

        if n is not None:
            rng = random.Random(seed)
            items = rng.sample(items, min(n, len(items)))

        with output_path.open("w", encoding="utf-8") as f:
            for item in items:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")

        return output_path

    # -------------------------
    # Pretty printing
    # -------------------------

    def pretty_print(
        self,
        item: Union[str, Item],
        molecule: Optional[str] = None,
        show_orca: bool = False,
        show_eval: bool = True,
    ) -> None:
        """
        打印一条题目，方便人工查看。
        """
        if isinstance(item, str):
            item = self.get(item)

        print("=" * 88)
        print(f"ID: {item.get('id')}")
        print(f"Category: {item.get('category')}")
        print(f"Difficulty: {item.get('difficulty')}")
        print("-" * 88)
        print("Question:")
        print(self.render_question(item, molecule=molecule))
        print("-" * 88)

        print("Reference workflow:")
        for idx, step in enumerate(item.get("reference_workflow", []), start=1):
            print(f"  {idx}. {step}")

        if show_orca:
            print("-" * 88)
            print("Reference ORCA input / pseudocode:")
            print(item.get("reference_orca_input_or_pseudocode", ""))

        if show_eval:
            ev = item.get("evaluation", {})
            print("-" * 88)
            print("Must have:")
            for x in ev.get("must_have", []):
                print(f"  + {x}")

            print("Should avoid:")
            for x in ev.get("should_avoid", []):
                print(f"  - {x}")

        print("=" * 88)

    # -------------------------
    # Simple evaluator helper
    # -------------------------

    def make_checklist(self, item: Union[str, Item]) -> Dict[str, Any]:
        """
        返回某条题的 checklist，方便你接入自己的自动评分器。
        """
        if isinstance(item, str):
            item = self.get(item)

        return {
            "id": item["id"],
            "category": item.get("category"),
            "must_have": item.get("evaluation", {}).get("must_have", []),
            "nice_to_have": item.get("evaluation", {}).get("nice_to_have", []),
            "should_avoid": item.get("evaluation", {}).get("should_avoid", []),
            "scoring_100": item.get("evaluation", {}).get("scoring_100", {}),
        }


def preview(dataset_path: Union[str, Path]) -> None:
    """
    快速预览。
    """
    ds = OrcaQABenchmark(dataset_path)

    print("\nDataset summary:")
    print(json.dumps(ds.summary(), ensure_ascii=False, indent=2))

    print("\nCategories:")
    print(ds.categories())

    print("\nExample item Q033:")
    ds.pretty_print("Q033", molecule="Loratadine", show_orca=True)

    print("\nRandom sample prompts:")
    batch = ds.sample(n=3, molecule="Curcumin", seed=123)
    for x in batch:
        print("\n" + "-" * 88)
        print(x["id"], x["category"])
        print(x["prompt"])


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Convenient reader for ORCA QA benchmark dataset."
    )
    parser.add_argument(
        "dataset",
        nargs="?",
        default="orca_qa_benchmark_v1.json",
        help="Path to JSON/JSONL/CSV dataset file or dataset directory.",
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Print dataset summary.",
    )
    parser.add_argument(
        "--show",
        type=str,
        default=None,
        help="Show one item by id, e.g. Q033.",
    )
    parser.add_argument(
        "--molecule",
        type=str,
        default=None,
        help="Replace {molecule} in the question template.",
    )
    parser.add_argument(
        "--category",
        type=str,
        default=None,
        help="Filter by category.",
    )
    parser.add_argument(
        "--difficulty",
        type=str,
        default=None,
        help="Filter by difficulty.",
    )
    parser.add_argument(
        "--sample",
        type=int,
        default=None,
        help="Randomly sample N prompts.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for sampling.",
    )
    parser.add_argument(
        "--export-prompts",
        type=str,
        default=None,
        help="Export prompts to JSONL.",
    )
    parser.add_argument(
        "--include-reference",
        action="store_true",
        help="When exporting prompts, include reference answers and evaluation checklist.",
    )

    args = parser.parse_args()

    ds = OrcaQABenchmark(args.dataset)

    if args.summary:
        print(json.dumps(ds.summary(), ensure_ascii=False, indent=2))

    if args.show:
        ds.pretty_print(args.show, molecule=args.molecule, show_orca=True)

    if args.sample:
        batch = ds.sample(
            n=args.sample,
            molecule=args.molecule,
            category=args.category,
            difficulty=args.difficulty,
            seed=args.seed,
        )
        for x in batch:
            print(json.dumps({
                "id": x["id"],
                "category": x.get("category"),
                "difficulty": x.get("difficulty"),
                "prompt": x["prompt"],
            }, ensure_ascii=False, indent=2))

    if args.export_prompts:
        out = ds.export_prompts(
            output_path=args.export_prompts,
            molecule=args.molecule,
            category=args.category,
            difficulty=args.difficulty,
            seed=args.seed,
            include_reference=args.include_reference,
        )
        print(f"Exported prompts to: {out}")

    if not any([args.summary, args.show, args.sample, args.export_prompts]):
        preview(args.dataset)
