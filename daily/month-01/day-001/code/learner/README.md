# 学习者实验代码区（Day 001）

本目录属于**学习者本人**，用于 LAB 001 的实际操作与练习代码。

- 开始实验前，在 `daily/month-01/day-001/` 目录运行：
  ```bash
  cp code/examples/hello_layers.c code/learner/hello_layers.c
  ```
- 之后按 [LAB.md](../../LAB.md) 在 `code/learner/` 中生成 `hello_layers`（可执行文件）、`hello_layers.s`（汇编文本）、`hello_layers.o`（目标文件）等；也可以在此独立修改/扩展自己的小实验。
- **AI 默认不得在此写入、覆盖或“代做”学习者的独立实现**；审查代码时先给问题与方向，除非学习者明确要求修复。
- 把自己的真实运行命令与输出记录到 [NOTES.md](../../NOTES.md) 的 A3 区与 [LAB.md](../../LAB.md) 第 7 节；不要把导师的预检输出当作自己的结果。
- 编译产物与临时文件不应提交 Git；如需保留某份汇编或测试输出作为证据，可先把关键文本粘贴到 NOTES 或明确 `git add -f` 某个学习证据文件（遵循仓库 Git 规则）。
- 2026-12-26 首次间隔复习期间，学习者新增 `buf.c`，用于观察 `fflush(stdout)` 与重定向到文件时的缓冲/刷新行为；真实命令与输出记录在 [NOTES.md](../../NOTES.md) A6 与 `state/SESSION_LOG.md` S-002。可执行文件 `buf` 与运行输出 `out.txt` 由 `.gitignore` 忽略，不提交 Git。

[返回 Day 001 学习导航](../../README.md) ｜ [查看实验](../../LAB.md)
