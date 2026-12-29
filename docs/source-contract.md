# 唐朔飞《计算机组成原理》第3版源码约定
原 PDF 436 物理页。物 1 内封、2 内容提要/版权、3–6 目录 I–IV。印1–430 对应物7–436，印2/40/216/218/374/430 原出版白背，保留；印1/39/217/373 篇扉。无原外封、前言、背封；不伪造。成品 185×260 mm。原扫描仅逐页视觉判读，不使用 OCR、MinerU、PDF 文本提取。现代新增内容不伪作原书。
- 入口 latex/main.tex；分段入口自行 \documentclass{tang3}、\begin{document} 加逐页 \input{pages/pNNN.tex}，XeLaTeX 连编两次。不要更改共享宏；需变更先协调。
- \TSPage{印号}{章号}{章名} 常页；\TSChapterPage{印号}{章号}{章名} 章首；\TSPartPage{印号}{篇号}{篇名}{原书简介} 篇扉；\TSBlankPage{印号} 仅真的白背页。真实章节锚 ts.p.N、ts.ch.N、ts.part.N。源页末用 \par，避免额外空页；局部 \enlargethispage 或小量调间距，不盲压字号。
- \TSSection{4.1}{标题}{页号}、\TSSub{4.1.1}{标题}{页号} 章节锚 ts.s.4.1；附录 \TSAppendix{4A}{标题}{页号}，锚 ts.app.4A；\TSReferencesPage{429}。
- \TSRef{fig.4.1}{图4.1} 跳真图；\TSCaption{4.1}{题注}，\TSTableCaption{4.1}{题注}，\TSRef{tab.4.1}{表4.1}；无编号图不补造编号。独立矢量 TikZ 可放 latex/figures/。内部用 \TSAnchor{...}，编号保留原书；不使用整页图片。
- \begin{question}{c04.hw.001}{exercise}\TSQuestion{c04.hw.001}{4.1}…\end{question}；\TSExerciseHead{4}{149} 思考题与习题。例题 \begin{question}{c04.ex.001}{example}\TSExample{c04.ex.001}{4.1}…\end{question} 接 \begin{answer}{c04.ex.001}{example}\TSAnswer{}…\end{answer}；跨页只保留一次 begin/end，图题的外置图用 questionfigure{题key}。题钥供后续做题本独立提取；不得泄漏答案。示例题若编号无小数，严格按原书传入显示号。 
- 可用 \TSBold、\TSTerm、\TSCircle{1}、\TSCode、\TSOmission。用 \frac/\dfrac，正常行内数学符号不滥用斜杠。 
- 仅本地；不得自动发布。内容和原页真实对应，限缩内容明确标注。

- answerfigure{题key} 显式归属浮动的解答图（可落在其他跨页解答的文件段）；题库筛选器必须整块排除。
