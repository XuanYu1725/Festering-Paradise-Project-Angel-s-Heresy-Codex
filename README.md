# Angel's Heresy Codex · Beet + Bolt 工具链

这是溃烂幻界「天使之异端法典」数据包的 **Beet + Bolt 构建层**。  
当前只负责把已有数据包接进可重复的构建，并用 Bolt 编译为可加载的数据包。  
游戏内容、数值、玩法和设定变更不在本层擅自决定，需另行确认后再写。

## 目标版本

- Java Edition **26.3**（Mojang 版本清单 `latest.release`；不含快照、pre、rc）
- 数据包格式 **121.0**（官方 26.3 说明与 Minecraft Wiki 一致）
- `beet.yml` 使用 `minecraft: "26.3"`，Beet 据此写出 `min_format` / `max_format` 为 `[121, 0]`

## 与 `main` 分支的关系

本仓库有两个分支：

| 分支 | 内容 |
| --- | --- |
| `datapack`（默认分支） | 本 Beet + Bolt 工具链，目标版本为 **26.3**。可安装的数据包是构建产物，不是仓库根目录。 |
| `main` | 仍保留面向 **1.21.11**（数据包格式 94.1）的手写数据包原稿，没有这套构建配置。 |

`src/` 里的函数、进度和按键探测来自 `main` 上已有的内容（命名空间 `fp`、`keybind`、`ve`），没有改写玩法。为在 26.3 中能够加载，按键探测谓词只做了格式字段的机械更新（`condition` 改为 `type`，`type_specific` 改为 `minecraft:type_specific/player`）。构建输出不要与 `main` 上的 1.21.11 包混用。

## 环境

- Python **>= 3.14**（Bolt 0.53 的要求）
- 已锁定依赖：Beet 0.122、Bolt 0.53、Mecha 0.107

## 构建

在工程根目录：

```bash
uv python install 3.14
uv venv --python 3.14 .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
uv pip install -r pyproject.toml
# 或：uv pip install beet bolt

beet build
```

输出在 `build/Festering-Paradise-Angel-s-Heresy-Codex/`，可直接作为数据包放入存档的 `datapacks` 目录。这是可再生成的产物，不要当源码修改。不要把仓库根目录直接丢进 `datapacks`。

监视改动并自动构建：

```bash
beet watch
```

链接到本地世界（可选，需本机 Minecraft 目录或设置 `MINECRAFT_PATH`）：

```bash
beet build --link "世界名"
```

## 开发约定（工具链）

- 新的 Bolt 源写在 `src/data/<命名空间>/function/` 下的 `.mcfunction` 中，可混写 Python 与命令
- `beet.yml` 里需要同时有 `require: [bolt]` 和 `pipeline: [mecha]`，缺少后者时源文件会被原样拷贝、Python 不会被编译
- Bolt/Mecha 里**缩进有语法意义**，不要把原版手写稿里的装饰性缩进直接搬进 Bolt 文件
- 构建会经 Mecha 重新格式化命令（例如把 `\` 续行折成单行，去掉部分空行/文件头注释）。语义应保持不变，但输出与手写原文不会逐字节相同
- 若编写新的 mcfunction 命名与目录结构，遵循轩宇版《命名和架构规范》

## 与现有 JS 工具链的关系

公开文档站仓库的 `npm run docs:dev` / `docs:build`（VitePress）和 `designs/名字管理器` 仍是文档站与名字工具，和本数据包构建互不替代。两边按仓库分开维护即可。

## 许可

与上游数据包相同，采用 [GNU GPL v3](LICENSE)。
