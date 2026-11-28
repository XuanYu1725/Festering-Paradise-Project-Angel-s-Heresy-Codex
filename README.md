# Angel's Heresy Codex · Beet + Bolt 工具链

这是溃烂幻界「天使之异端法典」数据包的 **Beet + Bolt 构建层**。  
`datapack` 分支现在是面向 Java Edition **26.3** 的干净工具链：不含旧的玩法代码，也不在本层擅自加入游戏设计、数值或设定。

数据包源码的命名与目录结构遵循 **轩宇版**《命名和架构规范》。不要混用伊桑简版约定。

## 目标版本

- Java Edition **26.3**（Mojang 版本清单 `latest.release`；不含快照、pre、rc）
- 数据包格式 **121.0**
- `beet.yml` 使用 `minecraft: "26.3"`，Beet 据此写出 `min_format` / `max_format` 为 `[121, 0]`

## 与 `main` 分支的关系

| 分支 | 内容 |
| --- | --- |
| `datapack`（默认分支） | 26.3 的 Beet + Bolt 工具链与空的 `src/` 骨架。旧的法杖、按键探测、粒子法阵等**不在本分支构建中**。可安装的数据包是 `beet build` 产物，不是仓库根目录。 |
| `main` | 面向 **1.21.11**（数据包格式 94.1）的手写数据包原稿（约 `c771f74`），没有这套构建配置。查阅旧实现请看该分支，不要把仓库根目录或任何参考副本当成可加载包。 |

不要把 26.3 的构建结果和 `main` 上的 1.21.11 包混用。

## 源码骨架（轩宇版）

构建入口是 `src/`（见 `beet.yml` 的 `data_pack.load`）。当前没有已实现的游戏函数、进度或谓词。`src/CONVENTIONS.md` 记录轩宇版目录约定，会随构建进入数据包根目录，不是游戏资源。

以后新增的数据包代码放在 `src/data/fp/` 下，并遵守轩宇版，例如：

- 函数名只用小写字母、数字、下划线和点，采用蛇形命名
- 过程入口使用该目录下的空名称函数：`proc/.mcfunction`，步骤为 `proc/step_1.mcfunction` 等；需要转发时由空名称函数分发到 `proc/var1/.mcfunction`
- 类名大驼峰、属性小驼峰，记分板或标签里写成 `Class.attr`；类的方法放在 `<类名>/` 目录，成员方法以 `_` 开头，私有静态方法以 `__` 开头，私有成员方法以 `.` 开头（如 `.func.mcfunction`）；实例化函数为 `class/new`
- 临时变量用 `#temp_` 前缀，且不可跨 tick；常量用 `#` 前缀并全大写；数字字面量放在 `Const` 记分项下
- 不要使用伊桑简版的 `#temp`（无下划线）、`__validate` 以及那套字段/属性/继承约定

尚未经确认的玩法、物品、数值和设定不要写进本仓库。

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

Beet 在数据包完全没有函数时不会写出输出目录，因此 `plugins.include_conventions` 会把 `src/CONVENTIONS.md` 放进数据包根目录。该文件只是约定说明，不是游戏资源。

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

- 新的 Bolt 源写在 `src/data/fp/function/` 下的 `.mcfunction` 中，可混写 Python 与命令
- `beet.yml` 里需要同时有 `require: [bolt]` 和 `pipeline: [mecha]`，缺少后者时源文件会被原样拷贝、Python 不会被编译
- Bolt/Mecha 里**缩进有语法意义**，轩宇版手写稿里给 `scoreboard` 初始化用的装饰性缩进不能直接搬进 Bolt 文件
- 构建会经 Mecha 重新格式化命令；输出与手写原文不会逐字节相同

## 与现有 JS 工具链的关系

公开文档站仓库的 `npm run docs:dev` / `docs:build`（VitePress）和 `designs/名字管理器` 仍是文档站与名字工具，和本数据包构建互不替代。两边按仓库分开维护即可。

## 许可

与上游数据包相同，采用 [GNU GPL v3](LICENSE)。
