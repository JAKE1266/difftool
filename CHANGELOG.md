# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。
## [1.0.2] - 2026-12-13

### 修复
- 内嵌的 cjktable 移入 `difftool._vendor`,安装时不再往环境里装顶层 `cjktable` 包。
  此前与真正的 cjktable(0.2.0)或其他同样内嵌它的系列工具一起安装时会互相覆盖:
  cjktable 被静默降级为 0.1.0、`wrap` 不可用
- 内嵌的 cjktable 副本随包附带 MIT 许可证

### 变更
- 新增源码布局回归测试,共 24 个单元测试

## [1.0.1] - 2026-11-30

### 修复
- CI 改为真实 wheel 构建与仓库外离线安装,覆盖 Ubuntu 24.04、Windows、macOS Intel
- 内嵌 cjktable 并移除 Git 运行时依赖,确保干净环境可独立安装
- CLI 标准流统一 UTF-8,修复 cp1252 终端中文帮助/JSON 输出崩溃
- 冒烟改用跨平台 Python 脚本,正确处理“有差异退出码 1”
- 新增 2 个编码回归测试,共 23 个单元测试

## [1.0.0] - 2026-11-21

### 新增
- 三种对比模式:unified(上下文行数可调)、并排(左旧右新,CJK 对齐)、
  词级(`[-旧] [+新]` 内联标记)
- 结构化 opcodes(JSON):tag / 起止 / 行内容,与 difflib 一致
- 统计与相似度:相同 / 替换 / 删除 / 新增行数、变更块数、SequenceMatcher ratio
- 二进制文件检测(含 NUL 字节即拒绝文本对比)
- 退出码约定:`0` 相同 · `1` 有差异 · `2` 用法/IO 错误
- 21 个单元测试(已知输入→输出锚定);GitHub Actions 三系统 × 三 Python 版本 CI
