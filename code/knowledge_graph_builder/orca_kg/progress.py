from __future__ import annotations

from contextlib import contextmanager
from typing import Iterator


class _NoOpProgress:
    def update(self, n: int = 1) -> None:
        return None

    def close(self) -> None:
        return None

    def set_postfix_str(self, s: str) -> None:
        return None


class _SimpleProgressBar:
    def __init__(self, total: int, desc: str = "Progress", unit: str = "it") -> None:
        self.total = max(0, total)
        self.desc = desc
        self.unit = unit
        self.current = 0
        self.postfix = ""
        self._print()

    def update(self, n: int = 1) -> None:
        self.current += n
        if self.current > self.total:
            self.current = self.total
        self._print()

    def set_postfix_str(self, s: str) -> None:
        self.postfix = s or ""
        self._print()

    def close(self) -> None:
        print()

    def _print(self) -> None:
        width = 30
        ratio = 1.0 if self.total == 0 else min(1.0, self.current / self.total)
        filled = int(width * ratio)
        bar = "#" * filled + "-" * (width - filled)
        postfix = f" | {self.postfix}" if self.postfix else ""
        print(f"\r[{self.desc}] |{bar}| {self.current}/{self.total} {self.unit}{postfix}", end="", flush=True)


@contextmanager
def create_progress(total: int, desc: str = "Progress", enabled: bool = True, unit: str = "it") -> Iterator[object]:
    if not enabled:
        yield _NoOpProgress()
        return

    bar = None
    try:
        try:
            from tqdm.auto import tqdm
            bar = tqdm(total=total, desc=desc, unit=unit)
        except Exception:
            bar = _SimpleProgressBar(total=total, desc=desc, unit=unit)
        yield bar
    finally:
        if bar is not None:
            bar.close()
