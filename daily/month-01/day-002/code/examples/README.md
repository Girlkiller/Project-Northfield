# 示例代码（Day 002）

本目录保存导师为本学习日准备的**教学示例与实验脚手架**，与学习者的独立实现严格区分。示例不是考核答案，也不能冒充学习者独立完成的代码。

| 文件 | 作用 | 备注 |
| --- | --- | --- |
| [inspect_sizes.c](inspect_sizes.c) | C 观察程序：打印 `CHAR_BIT`、常见类型与定宽无符号整数的 `sizeof`（字节数），以及 `uint8_t`/`uint16_t`/`uint32_t`/`uint64_t` 的十六进制与十进制输出；演示 `%02X`/`%04X`/`%08X` 的固定宽度显示 | 由导师准备；在 macOS arm64 / Apple clang 预检可编译运行，预检记录见 [LAB.md](../../LAB.md) 第 6 节。预检输出不是学习者实验结果。 |

- 学习者的实验文件应复制到 `../learner/` 下（例如 `code/learner/inspect_sizes.c`），不要直接修改本目录中的示例。
- 本目录中不放置编译产物（`.o`、可执行文件、`.dSYM` 等）；学习者生成的产物留在 `code/learner/`，不提交到 Git（见仓库根目录 `.gitignore` 与 [learner/README.md](../learner/README.md)）。

[返回 Day 002 学习导航](../../README.md) ｜ [查看实验](../../LAB.md)
