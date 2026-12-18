# ZDEM 手册

[![Deploy](https://github.com/geovbox/zdem_doc/actions/workflows/deploy.yml/badge.svg)](https://github.com/geovbox/zdem_doc/actions/workflows/deploy.yml)
[![Stable version](https://img.shields.io/badge/稳定版-v2.2-blue.svg)](https://doc.geovbox.com/2.2/)
[![Dev version](https://img.shields.io/badge/开发版-v2.4beta-orange.svg)](https://doc.geovbox.com/latest/)
![Repository size](https://img.shields.io/github/repo-size/geovbox/zdem_doc)
[![Sphinx](https://img.shields.io/badge/Powered%20by-Sphinx-orange.svg)](http://www.sphinx-doc.org/)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-blue.svg)](https://creativecommons.org/licenses/by-nc/4.0/deed.zh)

[在线阅读（v2.2）](https://doc.geovbox.com/2.2/) |
[PDF 下载（v2.2）](https://doc.geovbox.com/2.2/zdem_doc.pdf) |
[开发版（latest）](https://doc.geovbox.com/latest/) |
[文档源码](https://github.com/geovbox/zdem_doc) |
[ZDEM 官方网站](https://geovbox.com)



欢迎来到 [ZDEM](https://geovbox.com/) 的世界，`ZDEM` 是一个用于构造模拟的二维离散元软件。

本项目开始于2019年初，由[李长圣](https://geovbox.com/lichangsheng/)维护的 `ZDEM` 手册，即可以作为日常参考，也可以作为离散元的入门读物。希望通过阅读本手册，能够让用户尽快掌握 `ZDEM` 的使用方法。

## 相关链接

- 官网：https://geovbox.com/
- 手册：https://doc.geovbox.com/

## 环境配置

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

依赖版本与 `environment.yml`（CI 使用）保持一致：Sphinx < 8、sphinx-design 0.5.0、sphinx_rtd_theme < 3。

## 编译生成文档

- 网页版

  ```bash
  make html          # 输出到 build/html/，线上部署使用 make dirhtml
  firefox build/html/index.html &
  ```

- PDF版

  两种方式都是先由 Sphinx 生成 `.tex`，区别在于用哪个引擎排版成 PDF：

  | 命令 | 排版引擎 | 本机要求 | 输出 |
  |---|---|---|---|
  | `make pdf`（推荐，与线上部署一致） | [tectonic](https://tectonic-typesetting.github.io/) | 只需一个 tectonic 可执行文件，缺少的 LaTeX 宏包首次编译时自动下载 | `build/zdem_doc.pdf` |
  | `make latexpdf` | `latexmk` + `xelatex` | 完整的 TeX Live 及 ctex、xeCJK、中文字体等宏包（见 `scripts/setup-latex.sh`） | `build/latex/zdem_doc.pdf` |

  安装 tectonic（Linux x86_64，单个静态可执行文件，不需要 conda 或 root）：

  ```bash
  mkdir -p ~/.local/bin
  curl -fsSL https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%400.17.0/tectonic-0.17.0-x86_64-unknown-linux-musl.tar.gz \
    | tar xz -C ~/.local/bin
  tectonic --version        # 应输出 Tectonic 0.17.0
  ```

  如果提示 `tectonic: command not found`，执行 `echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc`。
  其他安装方式：官方脚本 `curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh`
  （它会把 `tectonic` 下载到当前目录，需要再 `mv tectonic ~/.local/bin/`）；已经装了 conda 的也可以用 `conda install -c conda-forge tectonic`。

  编译：

  ```bash
  make pdf                  # 首次运行需联网下载 LaTeX 宏包，较慢
  evince build/zdem_doc.pdf &
  ```

  `make optimize_pdf` 会在 `make pdf` 之后用 ghostscript（`gs`）压缩 PDF 体积，线上部署使用的就是这个命令。

- 详细过程见 https://github.com/geovbox/zdem_doc/wiki

## 版本说明

| 版本 | 在线阅读 | PDF |
|---|---|---|
| 2.4beta（开发版，持续更新） | https://doc.geovbox.com/latest/ （即 `/2.4beta/`） | https://doc.geovbox.com/latest/zdem_doc.pdf |
| 2.2（稳定版，已冻结） | https://doc.geovbox.com/2.2/ | https://doc.geovbox.com/2.2/zdem_doc.pdf |
| 1.4（VBOX，旧版） | https://doc.geovbox.com/1.4/ | |

网页左侧栏顶部的下拉框可以在各版本之间切换，版本列表见仓库根目录的 `versions.json`。

发布方式：
- 推送到 `master`：构建 `source/conf.py` 中 `version` 对应的版本，部署到 `/<version>/`，并让 `latest` 指向它。
- 推送标签 `v<version>`（如 `v2.2`）：只构建并部署该版本的目录，不改动 `latest`。

文档的维护可以通过如下方式：

- 发送相关建议或投稿至 `sheng0619@163.com`

## 致谢

[gmt-china](https://github.com/gmt-china) 的开源项目 [GMT_docs](https://github.com/gmt-china/GMT_docs)，对本手册的编写起到了很大的帮助作用。

## 许可协议

本作品采用 [知识共享署名-非商业性使用 4.0 国际许可协议](http://creativecommons.org/licenses/by-nc/4.0/) 进行许可。任何人都可以自由地分享、修改本作品，但必须遵循如下条件：

- 署名：必须提到原作者，提供指向此许可协议的链接，表明是否有做修改
- 非商业性使用：不能对本作品进行任何形式的商业性使用
