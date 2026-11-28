"""把 src/CONVENTIONS.md 纳入数据包根目录，使空骨架也能写出构建产物。不含游戏内容。"""

from pathlib import Path

from beet import Context, TextFile


def beet_default(ctx: Context):
    path = Path(ctx.directory) / "src" / "CONVENTIONS.md"
    if path.is_file():
        ctx.data.extra["CONVENTIONS.md"] = TextFile(source_path=path)
