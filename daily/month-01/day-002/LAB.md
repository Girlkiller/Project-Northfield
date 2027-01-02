# Day 002 · 二进制、十六进制与数据表示 — 实验（LAB）

> 学习日：Day 002（`day-002`）｜ 对应知识点：`CS-BIN-001`、`CS-BIN-002`｜ 建议实验时间：约 20 分钟（含修改、观察与记录）
>
> **核心原则**：**先预测，再运行，如实记录。** 本文件明确区分“预期结果（概念层面）”“初始化环境预检记录（AI 验证）”与“学习者的实际结果”。**预检输出不是你的实验结果**；你必须在 `code/learner/` 中亲自执行命令并填写自己的真实记录。不得把本文件第 5/6 节的内容抄成第 7 节。

## 1. 实验目的

对应 README 学习目标 3～5：

1. 在**你自己的机器**上实际观察 `CHAR_BIT` 与常见 C 类型的 `sizeof`（字节数），理解“位 / 字节 / 字”的区别与平台差异，而不是背数字。
2. 观察定宽无符号类型（`uint8_t`、`uint16_t`、`uint32_t`、`uint64_t`）的十进制与十六进制输出，验证 **1 字节 = 2 个十六进制位、4 字节 = 8 个十六进制位**。
3. 自己修改示例中的数值并重新编译运行，对比**预测 vs 实际**，建立手工进制转换与 C 输出之间的对应关系。
4. 观察固定宽度显示（`%02X`、`%04X`、`%08X`）与前导零的作用，能解释“数值相同但显示宽度不同”。
5. 用真实输出回答分析题 Q1～Q5，并记录至少一处与预期不一致或需要修正的地方。

## 2. 环境与工具

- 课程初始化时检测环境：macOS 26.5.2（Build 25F84）、Apple Silicon（arm64）、16 GiB 内存；Xcode Command Line Tools 可用；C 编译器 Apple clang 21.0.0（`clang-2100.1.1.101`）。**以你当前机器实际版本为准**；若换机器/平台，在 NOTES 注明。
- 工具：终端、`clang`（C17 编译）、`uname`、可选 `python3`（交叉验证）或 `hexdump`（扩展观察）。
- 前置知识：会 `cd`/`ls`/`cp`，会运行 `clang` 编译并执行小程序（Day 001 LAB 已实践）；不要求预先会位运算或汇编。
- 工作目录：`daily/month-01/day-002/`。

开始前可运行只读环境检查确认：

```bash
pwd
uname -m
clang --version | head -1
sw_vers 2>/dev/null || true
```

> 若某条命令在你的平台不存在或不适用，跳过并在 NOTES 中说明；不要为了“跑通”安装大型软件或修改系统配置。

## 3. 实验准备

1. 从仓库根目录进入本学习日目录：

   ```bash
   cd daily/month-01/day-002
   ```

2. 阅读示例源码 [code/examples/inspect_sizes.c](code/examples/inspect_sizes.c)，把它**复制**到学习者目录（不要直接修改示例目录中的文件）：

   ```bash
   mkdir -p code/learner
   cp code/examples/inspect_sizes.c code/learner/inspect_sizes.c
   cd code/learner
   ```

3. 在 [NOTES.md](NOTES.md) 的 **A1. 学习前的预测** 中，先写下你的预测（不查资料，写错也没关系，这是真实诊断证据）：
   - 预测本机上 `sizeof(char)`、`sizeof(short)`、`sizeof(int)`、`sizeof(long)`、`sizeof(long long)`、`sizeof(void *)`、`sizeof(uint32_t)` 分别是多少**字节**；哪些你认为由 C 标准保证，哪些由平台/实现决定？
   - 预测 `uint8_t 0x41` 的十进制和字符显示；`uint8_t 0xFF` 的十进制；`uint16_t 0x1234` 的十进制。
   - 预测不指定宽度（`%X`）时 `uint16_t small = 0x00AF` 的输出，与 `%04X`、`%08X` 有什么不同？为什么？
   - 选一个 0～255 的十进制数（例如你喜欢的日期数字），预测它的 8 位二进制和两位十六进制写法。

4. 准备好把每条命令的**真实终端输出**复制到 NOTES A3 与 LAB 第 7 节。不要只写“成功”。

> 分工说明：示例代码与实验步骤由导师准备并预检；**复制、预测、编译、运行、修改、观察、记录、分析、回答由学习者本人完成**。导师不把预检输出填进你的实际结果。

## 4. 实验步骤（可执行命令 + 观察点）

> 以下命令默认在 `code/learner/` 目录执行（除非明确说明）。若某步失败或输出与预期不同，**先原样记录命令与错误信息**，再检查原因。

### 步骤 1｜编译并运行示例，观察类型大小与十六进制输出

```bash
clang -std=c17 -Wall -Wextra -Wpedantic inspect_sizes.c -o inspect_sizes
./inspect_sizes
printf 'exit status: %s\n' "$?"
```

**观察点**：

- 编译器是否有警告/错误？逐字记录。
- `CHAR_BIT` 是多少？`sizeof(char)`、`short`、`int`、`long`、`long long`、`void *` 各是多少字节？
- `sizeof(uint8_t/uint16_t/uint32_t/uint64_t)` 是否等于 1/2/4/8？哪些与你的预测不同？
- `0x41` 的十进制与字符显示是什么？`0xDEADBEEF` 的十进制是多少？`uint64_t` 的十六进制与十进制是否拼写完整？
- 把完整真实输出（或关键完整行）记录到 NOTES A3 / LAB 第 7 节。

### 步骤 2｜修改自己的副本：加入你选择的数值

编辑 `code/learner/inspect_sizes.c`（不是示例目录），至少做以下改动：

- 把 `uint8_t a` 的值改为你自己选的一个 0～255 之间、你**手工预测过**的十进制或十六进制值（例如 `0x2A` 或 `173`）；
- 把 `uint16_t c` 或 `uint32_t d` 改为另一个你预测过的值；
- 增加至少一行你自己的 `printf`，同时输出该值的**十进制**与**指定宽度的十六进制**（如 `%02X` 或 `%04X`）。

重新编译运行，记录完整命令与真实输出：

```bash
clang -std=c17 -Wall -Wextra -Wpedantic inspect_sizes.c -o inspect_sizes
./inspect_sizes
```

**观察点**：

- 你选的十进制数与十六进制输出是否与手工预测一致？如果不一致，先别改代码“凑对”，把两边都记下来，检查转换或宽度哪里出错。
- `%02X`/`%04X` 的宽度是否影响数值？它改变了哪一部分（显示位数/补零）？
- 修改后是否引入新的编译警告？如何修正？（格式类型不匹配属于重要错误，见第 10 节。）

### 步骤 3｜固定宽度、前导零与不同位宽的对比

示例末尾已经包含 `small = 0x00AF` 的三行输出。请：

1. 运行并记录这三行的真实输出；
2. 在 `code/learner/inspect_sizes.c` 中把 `small` 改成另一个小于 `0x1000` 的 16 位值（例如 `0x000A` 或你选的值），重新编译运行；
3. 再在程序里额外输出同一数值的一个 8 位版本（若它在 0～255 内）或说明为什么不能放进 `uint8_t`；记录实际行为/输出（**不要**尝试用超出范围的赋值写死结论，只观察你实际写的程序）。

**观察点**：

- `%X`（无宽度）、`%04X`、`%08X` 输出分别是多少位？哪些补了前导零？它们表示的是同一个数值吗？
- `0x00AF`、`0xAF`、`0xA` 的数值关系是什么？如果写成 8 位/16 位/32 位位模式，分别应该有多少位？
- 注意：不要把“显示宽度”和“变量实际占多少字节”混为一谈；`sizeof(small)` 才是存储大小，`%04X` 是显示格式。

### 步骤 4｜手工转换与 C 输出交叉验证

取一个你手工转换过的值（推荐十进制 `173`，或你自己的选择，但必须自己先算）：

1. 在纸上/笔记里写出它的 8 位二进制与 2 位十六进制；
2. 把该值作为 `uint8_t` 的数值放进 `inspect_sizes.c` 并打印 `%08X` 与十进制；
3. （可选）用 Python 交叉验证：
   ```bash
   python3 -c 'n = 173; print(bin(n), hex(n), format(n, "08X"))'
   ```
   记录真实输出；注意 Python 的整数是任意精度，没有 C 的固定 8/16/32 位溢出概念。

**观察点**：

- 手工结果、C 输出、（若用）Python 输出三者是否一致？
- 8 位值用 `%08X` 显示为什么变成 8 位（如 `000000AD`）？其中哪些零是“8 位宽度” vs “32 位宽度”带来的？
- 在 NOTES 记录你如何发现并修正任何不一致（若有）。

## 5. 预期结果（概念层面，**不是学习者的实际结果**）

> 以下为基于示例代码与一般 64 位 macOS/arm64 平台的概念性预期，用来帮助你检查实验是否跑通；**不能作为你的实验结果填写**。不同平台/编译器/标准库版本可能不同，必须以你第 7 节真实输出为准。

- 在 macOS arm64 上，预期 `CHAR_BIT = 8`；一般会看到：`sizeof(char)=1`、`sizeof(short)=2`、`sizeof(int)=4`、`sizeof(long)=8`、`sizeof(long long)=8`、`sizeof(void *)=8`、`sizeof(size_t)=8`；定宽类型通常为 `uint8_t=1`、`uint16_t=2`、`uint32_t=4`、`uint64_t=8` 字节。
- 数值预期（概念）：
  - `uint8_t 0x41`：十六进制 `0x41`，十进制 `65`，按字符显示 `'A'`；
  - `uint8_t 0xFF`：十进制 `255`（8 位无符号最大值）；
  - `uint16_t 0x1234`：十进制 `4660`；
  - `uint32_t 0xDEADBEEF`：十进制 `3735928559`；
  - `uint64_t 0x0123456789ABCDEF`：十进制 `81985529216486895`。
- 固定宽度预期：`uint16_t small = 0x00AF` 时，`%X` 输出 `AF`，`%04X` 输出 `00AF`，`%08X` 输出 `000000AF`。三者数值相同，差别仅在显示宽度/前导零。
- 位宽关系预期：1 字节 = 8 位 = 2 个十六进制位；4 字节 = 32 位 = 8 个十六进制位。
- 实际是否完全符合？如果某行不同，先记录真实值，再检查编译器/平台/代码是否改动；**不要把预期抄成实际**。

## 6. 初始化环境预检记录（AI 验证，**不是学习者实验结果**）

> 预检由导师（AI）在 **2026-12-27** 使用仓库外临时目录执行，用于确认示例代码可编译、可运行、无明显警告，并在完成后删除临时目录；未修改学习者目录。记录仅用于核对示例质量，**不能当作学习者本人实验结果**。

- 预检环境：macOS 26.5.2（Build 25F84），`arm64`，Apple clang 21.0.0（`clang-2100.1.1.101`）。
- 预检命令：

  ```bash
  # 在仓库外临时目录中
  clang -std=c17 -Wall -Wextra -Wpedantic inspect_sizes.c -o inspect_sizes
  ./inspect_sizes
  ```

- 真实结果：编译退出码 `0`，无警告/错误；运行退出码 `0`；输出如下：

  ```text
  CHAR_BIT = 8 bit(s) per byte (this implementation)

  [sizeof: bytes]
  sizeof(char)      = 1
  sizeof(short)     = 2
  sizeof(int)       = 4
  sizeof(long)      = 8
  sizeof(long long) = 8
  sizeof(void *)    = 8
  sizeof(size_t)    = 8

  [fixed-width unsigned types]
  sizeof(uint8_t)   = 1
  sizeof(uint16_t)  = 2
  sizeof(uint32_t)  = 4
  sizeof(uint64_t)  = 8

  [decimal / hex / fixed-width display]
  uint8_t  0x41  decimal= 65  char='A'
  uint8_t  0xFF  decimal=255
  uint16_t 0x1234  decimal=4660
  uint32_t 0xDEADBEEF  decimal=3735928559
  uint64_t 0x0123456789ABCDEF  decimal=81985529216486895

  [width and leading zeros]
  uint16_t without width         = 0xAF
  uint16_t with %04X width      = 0x00AF
  uint32_t value in %08X width  = 0x000000AF
  ```

- 备注：预检只证明示例在生成时的环境可运行；学习者必须自己在 `code/learner/` 中实际复制、修改、编译、运行并记录真实输出。

## 7. 学习者的实际结果（由学习者运行后填写）

> 以下由学习者本人执行并记录真实命令与输出；导师可按学习者提供的原文转录并标注，**不得预填或抄入第 5/6 节**。当前：**待学习者运行**。

- 实际执行日期与起止时间（未精确计时可写“未计时”）：2027-01-02（未精确计时）
- 实际环境命令与输出（`uname -m`、`clang --version`、`printf` 等）：

  ```text
  （待学习者补充：尚未粘贴）
  ```

- 步骤 1 实际命令与完整输出：

  ```text
  CHAR_BIT = 8 bit(s) per byte (this implementation)

  [sizeof: bytes]
  sizeof(char)      = 1
  sizeof(short)     = 2
  sizeof(int)       = 4
  sizeof(long)      = 8
  sizeof(long long) = 8
  sizeof(void *)    = 8
  sizeof(size_t)    = 8

  [fixed-width unsigned types]
  sizeof(uint8_t)   = 1
  sizeof(uint16_t)  = 2
  sizeof(uint32_t)  = 4
  sizeof(uint64_t)  = 8

  [decimal / hex / fixed-width display]
  uint8_t  0x41  decimal= 65  char='A'
  uint8_t  0xFF  decimal=255
  uint16_t 0x1234  decimal=4660
  uint32_t 0xDEADBEEF  decimal=3735928559
  uint64_t 0x0123456789ABCDEF  decimal=81985529216486895

  [width and leading zeros]
  uint16_t without width         = 0xAF
  uint16_t with %04X width      = 0x00AF
  uint32_t value in %08X width  = 0x000000AF
  ```

  > 记录说明：以上为学习者 2027-01-02 在 `code/learner/` 亲自运行后粘贴的完整程序输出原文；命令回显、`uname -m`/`clang --version` 与 `exit status` 尚未粘贴，待补录。此记录不是从第 5/6 节预检抄录。

- 步骤 1 与预测的对比（哪些符合、哪些不符合）：
- 步骤 2 修改内容、实际命令与真实输出（含你选择的数值）：

  ```text
  （待填写）
  ```

- 步骤 2 手工预测 vs 实际输出：
- 步骤 3 `small` 修改值、实际命令与真实输出（`%X`、`%04X`、`%08X` 三行）：

  ```text
  （待填写）
  ```

- 步骤 4 手工二进制/十六进制、C 输出、（可选）Python 输出及对比：
- 遇到的错误/警告与修正过程（原始错误信息保留）：

  ```text
  （待填写）
  ```

- 我仍然不确定的地方：

## 8. 需要观察的现象与分析问题

回答以下问题并写入 NOTES A2/A4/A5 或 ASSESSMENT 相关位置；先独立回答，再请求提示：

- **Q1**：根据你的真实输出，`CHAR_BIT` 是多少？`int`、`long`、`void *` 各是多少位（不是字节，要换算）？哪些结论由 C 标准保证、哪些依赖平台/实现？为什么不能只背“int 是 4 字节”？
- **Q2**：`sizeof(uint32_t) == 4` 说明它占多少位？显示一个完整 32 位值需要几个十六进制位？为什么？（用 `16 = 2^4` 或“1 个十六进制位 = 4 位”解释。）
- **Q3**：`0x00AF`、`0xAF`、`0x000000AF` 的数值相同吗？为什么输出位数不同？前导零对数值、显示宽度、变量存储宽度分别有什么影响？
- **Q4**：`uint8_t` 的 `0xFF` 与 `uint16_t` 的 `0x00FF` 数值相同吗？它们各自占多少字节、多少位？完整位模式分别是什么？如果把 `0x00FF` 存进 `uint8_t` 会发生什么（先预测，再说明属于 Day 004 溢出主题，今天只需知道 8 位放不下 255 以上的值）？
- **Q5**：结合 `0x41` 的输出（十进制 65、字符 `'A'`）和 LESSON 第 6.4 节图示，解释“位模式本身没有固有含义”。至少举出两种不同的解释规则，并说明在 C 中是谁/什么决定解释（类型、格式说明符、编码约定等）。

## 9. 验证方法

- **交叉验证**：手工转换（位权求和/除基取余/4 位分组）+ C `printf`（如 `%X`）+ 可选 Python `bin()/hex()`；三者结果一致才更有说服力。注意 Python 整数为任意精度，不模拟固定宽度溢出。
- **边界检查**：至少测试 0、1、最大值（如 8 位的 255）和你选的中间值；检查前导零显示是否与预期宽度一致。若测试超出 8 位范围的值，先预测再如实记录（不要用有符号溢出或 `%d`/`%X` 参数类型不匹配来“测试”未定义行为）。
- **参数类型检查**：确认传给 `printf` 的参数类型与格式说明符匹配；查看 `-Wall -Wextra -Wpedantic` 是否给出警告，并用显式转换（如 `(unsigned)`）避免类型不匹配。
- **可复现记录**：记录完整编译命令、编译器版本、执行输出与退出状态；不要删掉失败的第一次尝试，保留它作为诊断证据。
- **区分显示与存储**：用 `sizeof` 验证存储字节数，用 `%0NX` 验证显示宽度；不要把两者混同。

## 10. 常见错误

| 现象 | 可能原因 | 排查方向 |
| --- | --- | --- |
| `printf` 输出奇怪的负数或与预期不符 | 格式说明符与参数类型不匹配（例如对 `uint32_t` 用 `%d`，或未转换直接把不匹配类型传给 `%X`）属于未定义行为 | 检查格式串：无符号十六进制用 `%X`/`%x` 且实参为 `unsigned int`（不足则显式转换）；查看编译器 `-Wall -Wextra` 警告 |
| 想显示 `00AF` 却只输出 `AF` | 没有指定宽度；`%X` 只输出有效位 | 使用 `%04X`（16 位）或 `%08X`（32 位）；位数宽度是最小宽度，不是截断 |
| 以为 `0x00AF` 与 `0xAF` 数值不同 | 混淆数值与前导零/显示宽度 | 用 `printf` 输出数值或 `==` 比较（`0x00AF == 0xAF` 为真）；宽度由格式或类型决定 |
| `sizeof` 输出不是预期字节数 | 平台/编译器/类型不同（如 Windows 的 `long` 4 字节 vs macOS/Linux 的 8 字节），或看错了类型 | 记录 `uname -m`/编译器版本；用 `<stdint.h>` 定宽类型；不要假设 `int` 大小 |
| 编译报 `format specifies type 'unsigned int' but the argument has type ...` | 类型与格式不匹配（如 `uint64_t` 用 `%X`，或 `uint8_t`/`uint16_t` 提升后的类型问题） | 按实际类型选择 `%X`/`%lX`/`%llX` 或标准 `<inttypes.h>` 的 `PRIX32`/`PRIX64`；或显式转换为匹配类型 |
| 出现 `implicit conversion loses integer precision` 等警告 | 把大值存入较窄类型（如把 32 位值赋给 `uint8_t`），或常量超出目标类型范围 | 先确认数值范围是否在目标宽度内；超出范围属于 Day 004 溢出主题，不要忽略警告 |
| 把示例目录中的 `inspect_sizes.c` 改了，但 `code/learner/` 运行的是旧副本 | 编辑/编译的不是同一路径 | `pwd`、`ls -l` 核对源文件路径与修改时间；重新编译后再运行 |
| 直接把本文件第 6 节预检输出抄进第 7 节 | 未亲自运行 | 必须自己复制、编译、运行并记录真实输出；即使结果相同也要如实记录自己的命令与时间 |

## 11. 扩展实验（选做，不纳入默认 60 分钟）

1. **换位宽观察**：在同一台机器上（如果可用）对比 `uint8_t`/`uint16_t`/`uint32_t` 的最大值（`UINT8_MAX`/`UINT16_MAX`/`UINT32_MAX`，来自 `<stdint.h>`），并预测 `2^n − 1` 的十进制与十六进制（`0xFF`、`0xFFFF`、`0xFFFFFFFF`）。
2. **进制查看器**：用 `printf '%X\n' 3735928559`（或自己写的小程序）验证 `0xDEADBEEF`；在 shell 中测试十六进制字面量 `echo $((0x10))`，解释结果为什么是 16。
3. **字节查看**：在临时文件上运行 `hexdump -C`（若本机有）观察每行 16 个字节的十六进制显示；注意这是**文件中实际字节**的显示，不要把多字节整数的字节顺序（Day 016）与书写顺序混淆。
4. **Python 交叉检查**：用 `bin()`、`hex()`、`format(n, '08X')` 验证多个值，并比较 Python 任意精度整数与 C 固定宽度类型（`uint8_t` 等）在范围上的区别。
5. **额外观察**：查看 `uint8_t a = 'A';` 与 `uint8_t a = 0x41;` 的输出是否相同，解释字符字面量在 C 中的整数值（ASCII 环境）与字符编码约定的关系。
