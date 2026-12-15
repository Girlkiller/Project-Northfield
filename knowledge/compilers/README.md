# 编译原理（compilers）

> 领域前缀：`COMP` ｜ 上级索引：[knowledge/INDEX.md](../INDEX.md) ｜ 课程大纲：[curriculum/SYLLABUS.md](../../curriculum/SYLLABUS.md)

## 定位

研究如何把源语言程序翻译为可执行表示，并在翻译中做语义检查与优化；同时研究解释器、虚拟机与 JIT/AOT 等执行方式。

## 核心范围

- 词法分析、语法分析、AST、语义分析
- IR、SSA、编译优化、代码生成
- 汇编、链接、装载
- 解释器、虚拟机、JIT、AOT
- LLVM 与真实语言工具链源码研究

## 编号示例（命名约定）

- `COMP-AST-001 抽象语法树`
- `COMP-IR-001 IR 与 SSA`
- `COMP-OPT-001 编译优化`
- `COMP-LINK-001 链接与装载`

## 当前状态

- 当前暂无已建立的知识点文件；相关知识点（如 `COMP-AST-001` 等编号示例仅表示命名约定，不代表已建文件）会在对应学习日准备时按模板创建，不预建空壳。

## 维护规则

- 新知识点在对应学习日正式准备时按 [KNOWLEDGE_POINT.md](../../templates/KNOWLEDGE_POINT.md) 建立，`mastery` 初始为 `L0`。
- 只有真实回答、实验、代码、变式或复习证据才能改变掌握等级与复习日期；等级同步到 [技能矩阵](../../profile/SKILL_MATRIX.md) 与 [复习队列](../../profile/REVIEW_QUEUE.md)。
- 全局依赖、前置知识与后续用途以 [KNOWLEDGE_GRAPH.md](../../curriculum/KNOWLEDGE_GRAPH.md) 为准；本页只说明领域范围与入口。
