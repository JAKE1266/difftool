# difftool

> 零依赖的文本差异工具:unified / 并排 / 词级三种模式,相似度与统计一行看全。
> 标准库 `difflib` 封装,左列 CJK 对齐来自内嵌的同系列微库 cjktable。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-24%20passing-success)

## ✨ 特性

- 🧱 **三种模式**:unified(上下文行数可调)/ 并排(左旧右新)/ 词级(`[-旧] [+新]`)
- 📊 **相似度与统计**:相同/替换/删除/新增行数、变更块数、SequenceMatcher ratio
- 🈶 **中文友好**:并排左列按显示宽度截断对齐(全角 2 列)
- 🚫 **二进制检测**:含 NUL 字节即拒绝文本对比并说明
- 📤 **`--json`**:opcodes + 统计 + 相似度,结构化输出
- 🚦 **退出码约定**:`0` 相同 · `1` 有差异 · `2` 用法/IO 错误(脚本可直接判断)
- 🧪 **24 个单元测试**(已知输入→输出锚定);三系统 × 三 Python 版本真实 wheel CI

## 📦 安装

```bash
git clone https://github.com/JAKE1266/difftool.git
cd difftool
pip install .
difftool --help                  # 安装后直接使用

PYTHONPATH=src python -m difftool --help   # 或不安装,从源码运行
```

## 🚀 快速上手

```bash
difftool old.txt new.txt                    # unified diff
difftool old.txt new.txt --mode side        # 并排
difftool old.txt new.txt --mode word        # 词级内联
difftool old.txt new.txt --stat             # 相似度 + 行数统计
difftool old.txt new.txt --json             # 结构化输出
```

### 效果预览

```
$ difftool old.txt new.txt --mode side
                                旧文件  │  新文件
------------------------------  ╪  ------------------------------
  apple                         │    apple
  banana                        │    banana
- cherry                        │  + grape
  date                          │    date
-                               │  + elderberry

$ difftool old.txt new.txt --mode word
apple banana [-cherry] [+grape] date [+elderberry]
```

## ❓ 常见问题

**Q: 为什么「有差异」的退出码是 1?**
沿用 diff / git 的约定:0 = 相同,1 = 有差异,2 = 用法/IO 错误——脚本可以直接
用退出码分支,不需要解析输出。

**Q: 词级模式怎么切词?**
按空白与常见标点切 token;连续的删除/新增合并展示为 `[-旧] [+新]`。

**Q: 二进制文件怎么办?**
检测到 NUL 字节即视为二进制,拒绝文本对比并说明(退出码 2)。

**Q: 想发布到 PyPI?**
`difftool` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
difftool/
├── .github/workflows/ci.yml   # CI:真实 wheel × 三系统 × Python 3.9-3.13
├── src/
│   └── difftool/
│       ├── _vendor/cjktable/      # 私有内嵌的 CJK 排版微库(不安装为顶层包)
│       ├── core/
│       │   ├── differ.py          # unified / 结构化 / 词级 / 相似度 / 统计
│       │   └── render.py          # 并排渲染(排版来自私有内嵌的 cjktable)
│       └── cli.py                 # 命令行入口
├── tests/                     # 24 个单元测试 + 已安装冒烟
├── MANIFEST.in
└── pyproject.toml
```

## 🧪 开发与测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] `--color` ANSI 高亮
- [ ] 目录级对比(多文件批量)
- [ ] 忽略空白/大小写选项

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
