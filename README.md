# 计算机组成原理（第3版）

唐朔飞 编著，高等教育出版社，ISBN 978-7-04-054518-0，2020 年 10 月第 3 版，2020 年 12 月第 2 次印刷。

本工程为可编辑 LaTeX 重建版本，正文、习题、例题和解答按语义源文件组织，图表以可编辑矢量绘制。原扫描共 436 个物理页：6 页卷前（内封、版权及目录），430 个正文印页槽，包含6个原有出版留白（印2、40、216、218、374、430）。保留原书版面结构和印页编号，未添加源扫描不存在的外封、前言或封底。对必要的受限操作性内容已明确节略，其余普通教学内容保留。

## 编译

Windows 上安装 XeLaTeX（TeX Live 或兼容发行版）及常用 `ctex` 字体和宏包。Python 3 与 `PyMuPDF` 用于成品验收：`python -m pip install pymupdf`。在项目根运行 `powershell -ExecutionPolicy Bypass -File .\build.ps1`；双编通过并完成实际印页及链接检查后输出 `dist/计算机组成原理（第3版）.pdf`。

## 项目目录

- `latex/info/`：本仓库源码地址与交流群信息。

- `latex/main.tex`：卷前与所有印页的主控文件。
- `latex/tang3.cls`、`latex/tang3-style.sty`：统一排版及语义接口。
- `latex/front/`、`latex/pages/`：卷前和按印页组织的内容。
- `latex/figures/` 以及其他实际依赖：矢量绘图。
- `tools/audit-book.py`：自动检查生成 PDF 与语义源文件。
- `docs/`：语义接口说明与验收结果。

`question`、`answer`、`questionfigure`、`answerfigure` 使用独立稳定键，为后续做题本抽取提供语义边界，跨页题目不重复。本项目经授权发布。成品 PDF 见 [Releases](https://github.com/ai-npee/computer-organization-tang-shuofei-3e/releases)，正式版在内封后新增开源信息与交流页，共437个物理页。

### 已知技术细节
个别数学字体在完整 PDF 中的字符映射可能影响复制或搜索（如印17、250、293求和符及印11、19、259–267、279/280/292的括号），视觉字形已与校样核验一致。复制精确公式时请使用 LaTeX 源码。原书可确认的个别文字或图注笔误按原印保留，不擅自补改。


## 交流和许可

QQ 群 496182293：[加入交流群](https://qm.qq.com/q/saxNRxmHaC)。MIT 许可证仅适用于能够依法授权的原创排版代码、样式、工具及文档，不代表原教材文字、图表或封面获得 MIT 许可，详见 [NOTICE](NOTICE.md)。
