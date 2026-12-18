# ZDEM 手册（zdem_doc）

二维离散元构造模拟软件 ZDEM 的中文用户手册，用 Sphinx（reStructuredText）编写。
线上按版本分目录：`/2.4/`（开发版，`latest` 指向它）、`/2.2/`（稳定版，已冻结）、`/1.4/`（旧版）。每个版本目录下的 PDF 都是 `zdem_doc.pdf`。

## 项目结构

```
source/
  conf.py              Sphinx 配置；手册版本号 version（决定部署目录、标题、PDF 封面）和 rst_prolog 中的软件版本 |zdem_latest_release| 在这里维护
  index.rst            首页 + 总目录（toctree）
  introduction.rst  use/  push/  clac/  struct/  strainstress/  cmd/  theory/  ...  各章节
  cmd/*.rst            命令参考，每个命令一页（ball、gline、prop、range、zdem、zdem2jpg、zdemss …）
  struct/exN_*/        构造模拟示例：index.rst + 示例脚本 *.py（ZDEM 脚本，不是 Python）+ 结果图片
  strainstress/        应力应变处理流程（含 Slurm 作业脚本 job*.sh）
  clac/                提交计算（Slurm、DeepSeek Harness + DSH-SLOP）
  gallery/             图库：gallery.yaml + _templates/gallery.tmpl，由 sphinxcontrib.datatemplates 渲染
  _templates/          layout.html（侧栏外部链接、Bing 站内搜索、百度统计）、versionswitcher.html（版本下拉框）、gallery.tmpl
  _extensions/         templatebridge.py：给 Jinja2 增加 filemd5 过滤器（conf.py 中 template_bridge 启用）
  _static/custom.css   通过 html_css_files 加载
  zdem_style.sty       LaTeX/PDF 样式
.github/workflows/     deploy.yml（推送 master 或 v* 标签后构建并按版本部署到 gh-pages）、preview-pr.yml、check-links.yml
.readthedocs.yaml      RTD 预览，使用 environment.yml
versions.json          侧栏版本切换列表（唯一来源）：conf.py 构建时读入作为后备，master 部署时发布到站点根目录
```

目录名中的拼写（`clac`、`ex3_syn_sedimentaion`、`updatepostion`）已经是线上 URL 的一部分，不要改名。

## 构建与检查命令

```bash
pip install -r requirements.txt            # 或 conda env create -f environment.yml，然后再 pip install -r requirements.txt
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt   # 本机推荐：Makefile 会自动使用 .venv/bin/sphinx-build
make dirhtml                               # 线上使用的 HTML，输出到 build/dirhtml/
make html                                  # 普通 HTML，输出到 build/html/
make pdf                                   # 用 tectonic 排版，输出到 build/zdem_doc.pdf（与 CI 一致，推荐）
make latexpdf                              # 用本机 TeX Live 的 latexmk + xelatex 排版，输出到 build/latex/zdem_doc.pdf
make optimize_pdf                          # 先 make pdf，再用 ghostscript（gs）压缩 PDF 体积，CI 部署时使用
make linkcheck                             # 检查外部链接
make dirhtml BUILDDIR=/tmp/xxx             # 构建到仓库外，不污染工作区
```

改完以后的“测试”：用 `make dirhtml` 构建，要求 **0 个 WARNING**（Makefile 已带 `-n` nitpicky）。
改了数学公式、表格、图片或 LaTeX 样式时，再跑一次 `make pdf`，要求日志中 **0 个 warning**（`grep -ci warning` 的结果为 0）。
  - 已处理过的几类：数学公式中的 Unicode 希腊字母（缺字）、JPEG 的 Exif/JFIF 分辨率不一致（用无损方式删除 Exif 段，不要重新压缩）、
    FontAwesome 图标（conf.py 中 `iconpackage=none`）、封面造成的 `@page.1` 重复（封面里设置 `pageanchor=false`）、
    代码块跨页产生的 Underfull \vbox 和松散行产生的 Underfull \hbox（在 `zdem_style.sty` 末尾调整了阈值；Overfull 仍会报告，必须修复）。
验证 PDF 时要用**全新的 BUILDDIR**（例如 `make pdf BUILDDIR=/tmp/xxx`）。如果复用 dirhtml 留下的 doctrees 缓存，Sphinx 不会重新解析 gallery 等页面，LaTeX builder 下才会出现的错误就被掩盖了。

### 两种 PDF 构建方式

两种方式都是先由 Sphinx 生成 `build/latex/zdem_doc.tex`，区别只在于用哪个引擎把 `.tex` 排成 PDF：

| | `make pdf` | `make latexpdf` |
|---|---|---|
| 来源 | 本项目 Makefile 自定义的目标 | Sphinx 自带的目标 |
| 排版引擎 | [tectonic](https://tectonic-typesetting.github.io/)（内核与 XeLaTeX 相同） | `latexmk` + `xelatex`（`conf.py` 中 `latex_engine = "xelatex"`） |
| 本机要求 | 一个 tectonic 可执行文件，缺少的宏包和字体在首次编译时自动联网下载并缓存 | 完整的 TeX Live，以及 ctex、xeCJK、中文字体等宏包（见 `scripts/setup-latex.sh`） |
| 输出 | `build/zdem_doc.pdf` | `build/latex/zdem_doc.pdf` |
| 使用者 | GitHub Actions（deploy.yml 中的 `setup-tectonic` + `make pdf optimize_pdf`） | 本机已经装了 TeX Live 的人 |

- 默认用 `make pdf`：它和线上部署是同一条路径，本地通过基本意味着 CI 也能通过。
  本机目前没有 xelatex，所以 `make latexpdf` 跑不起来。
- 安装 tectonic：本机（Ubuntu 20.04，WSL）**没有 conda**。用 GitHub Releases 的静态二进制文件，已验证 0.17.0 可以运行：
  ```bash
  mkdir -p ~/.local/bin
  curl -fsSL https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%400.17.0/tectonic-0.17.0-x86_64-unknown-linux-musl.tar.gz \
    | tar xz -C ~/.local/bin
  tectonic --version
  ```
  `~/.local/bin` 已经在 PATH 中。另一种方式是官方脚本 `curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh`，它会下载到当前目录，需要再移动到 PATH 中。
- 第一次运行 `make pdf` 需要联网下载宏包，比较慢，之后会走缓存。

## 依赖版本（有意锁定）

- `sphinx-design==0.5.0`，因此要求 `sphinx<8`；conf.py 中 `sphinxsetup` 的 `iconpackage` 选项要求 `sphinx>=7.4`。gallery.tmpl 用的是旧的 `+++` 卡片页脚语法，0.5.0 下没有警告；
  以后如果升级 sphinx-design（≥0.6 会提示 `design.card_legacy`），要同时把 `+++` 改成 `card-footer`。
- `sphinx_rtd_theme<3`：layout.html 覆盖的 `sidebartitle` 块是按 rtd-theme 2.x 的模板结构写的。
- `requirements.txt` 和 `environment.yml` 要保持一致，CI 两个都会安装。
- 中文搜索依赖 `jieba`，CJK 空格处理依赖 `sphinx-cjkspace`。

## 写作规范

- 标题层级：章节首页（如 `cmd/index.rst`、`struct/index.rst`）的顶级标题用 `####`，普通页面（包括 `struct/exN_*/index.rst`）用 `====`，再往下一级用 `----`。
- 代码和命令统一用双反引号 ``` ``code`` ```。单反引号会被渲染成斜体（title-reference），不要用。
- 中文后面紧跟行内标记时，标记前要留一个半角空格，例如 `例如 ``./data```，否则 docutils 不会识别。
- 不要混入全角空格（U+3000）、全角字母、全角句号“．”或 tab。
- 数学公式里的希腊字母必须写成 LaTeX 命令（`\rho \mu \eta \upsilon`），负号用 ASCII 的 `-`；
  直接写 Unicode 的 ρ、−，PDF 中会显示为空白。
- 修改 grid table 时，所有分隔线都要按列宽对齐（中文字符按 2 个字符宽度计算）。
- 链接仓库内的大文件（.sav、.dat）时，使用 `https://github.com/geovbox/zdem_doc/blob/master/source/...`。
  相对链接不会把文件复制到网站，会变成 404。
- 示例脚本、作业脚本使用 LF 换行（Slurm 拒绝 CRLF）。`license.rst`、`papers.rst`、`updatelog.rst` 目前是 CRLF，编辑时保持原样即可。
- 新增参考文献时，DOI/URL 末尾不要带句点，文章号要和 DOI 对应。

## 注意事项

- zdemss 的环境变量路径（T6 分区）统一为 `export PATH=/public1/home/sch3726/bin:$PATH`，`strainstress/set/index.rst` 和各 job*.sh 要保持一致。

- **命令关键字、命令行选项以 ZDEM 程序的实际实现为准**：发现疑似拼写错误时，先问作者再改，不要直接“纠正”。
  已确认：gline 用 `CRATIO`，zdem 用 `--strain-stress`，zdemss 用 `--showlabel`。
  已确认：命令只识别前三个字母（建议全拼）；`BOX` 的 `HEIGHT` 是上边界 y 坐标（不是高度），kn/ks/fric 是研究范围边界的参数、可省略（默认值均为 0.0）；颗粒超出研究范围时程序报错退出；`IMPLE` 的 `save` 会生成 `.sav` 文件。
- PDF/zip 文件名由 Makefile 的 `DOCNAME = zdem_doc` 决定，`conf.py` 的 `latex_documents`、`menu_links` 和 `deploy.yml` 要与它保持一致。
- `layout.html` 曾在 HTML 注释中携带 gitalk 的 clientSecret（注释也会输出到每个页面）。不要在模板里写任何密钥。
- `gallery.tmpl` 中的 `script` 分支是从 GMT_docs 继承来的（依赖 `gmtplot-<md5>` 标签），本项目没有用到；新增图库条目请用 `image` + `target`。
- `push.py` 等示例脚本使用 `.py` 扩展名，但内容是 ZDEM 命令脚本，不能用 Python 运行。

## 版本与发布

- **v2.2 已冻结**：对应 git 标签 `v2.2`，线上 `/2.2/`。master 上持续开发 **2.4**（`release = '2.4beta'`），线上 `/2.4/`，`latest` 指向它。
- 手册版本号只在 `conf.py` 中修改，分为两个变量，不要在其他地方写死版本号：
  - `version`（如 `2.4`）：部署目录 `/2.4/`、侧栏下拉框、PDF 页眉、PDF 元数据标题、deploy.yml 的标签校验。
  - `release`（如 `2.4beta`）：**只**显示在网页首页标题（`index.rst` 中的 `|release|`）和 PDF 封面（`\ZDEMDOCRELEASE`）上。
    正式发布时把 `release` 改为与 `version` 相同。
  `rst_prolog` 中的 `|zdem_latest_release|` 是 ZDEM **软件**的最新发布版本，和手册版本是两回事。
- 部署（`.github/workflows/deploy.yml`，所有部署排队依次执行）：
  - 推送 master：部署到 `/<version>/`，`latest` 指向它，并把 `versions.json` 发布到站点根目录。
  - 推送标签 `v<version>`：只更新 `/<version>/`，不动 `latest`。标签名必须与该提交的 `version` 一致，否则部署失败。
    已冻结的版本需要修正时，在该标签上开分支修改，再打新标签，或者把同名标签移过去后重新推送。
  - gh-pages 中其他目录原样保留：`1.4/`、`2.0/`，以及不再使用的 `2.x/`（最后一次部署时的旧内容，没有删除，避免外部链接失效）。
- 发布新版本（例如 2.4 正式版）的步骤：
  1. 把 `release` 从 `2.4beta` 改为 `2.4`（`version` 已经是 `2.4`）。
  2. 推送 master，打标签 `v2.4` 并推送，冻结 `/2.4/`。
  3. 开始下一个版本时，把 `version` 改为新版本号（如 `2.6`）、`release` 改为 `2.6beta`，并在 `versions.json` 中加入 `2.6`。
- 侧栏版本切换（`_templates/versionswitcher.html`）：线上优先读取 `/versions.json`，这样已冻结的旧版本也能看到新版本；
  读取失败时使用构建时的列表。切换时尽量停留在同一页面，目标版本没有该页面时跳到该版本首页。

## 待办（后续修复）

- 命令参考缺文档：以下命令或参数在示例脚本中用到了，但 `source/cmd/` 里没有对应说明，需要补页或补选项：
  - 命令：`HIST`（`HIST ID 1 INTERVAL 1000 , kinetic`）、`PLOT`（`PLOT hist 2 1`）、`DRAW`（`DRAW INTERVAL 200, bfill wall`）
    （`BOX`、`STOP`、`SAV` 已补：`cmd/box.rst`、`cmd/stop.rst`、`cmd/sav.rst`）
  - `SET` 参数：`frac`、`damp lsm`、`save`（set.rst 写的是 `sav`，ex8 脚本用的是 `save`）、`disk hex` / `disk 0`（set.rst 只写了 on/off）
  - `GEN grid idmin ...`（gen.rst 只写了 `GEN NUM`）
- 待作者确认：wall.rst 写“墙为一个射线，射线仅左边受力”，与 updatelog V2.1 的“墙默认为双面受力墙”矛盾，暂时不改。
- 待作者确认：license.rst 的协议标题仍是“ZDEM 2.1 用户使用协议 / 2021-06-17”（属于协议文本，没有随版本号改动）。
