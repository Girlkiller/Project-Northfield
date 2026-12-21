# Day 001 · 计算机系统全景：一行代码的旅程 — 实验（LAB）

> 学习日：Day 001（`day-001`）｜ 对应知识点：`CS-ARCH-001`｜ 建议实验时间：约 20 分钟（含观察与记录）
>
> **核心原则**：**先预测，再运行，如实记录。** 本文件明确区分“预期结果”“初始化环境预检记录（AI 验证）”与“学习者的实际结果”。AI 预检输出**不是**学习者实验结果；学习者必须亲自在 `code/learner/` 中执行命令并填写自己的真实记录。

## 1. 实验目的

对应 README 学习目标 4 与完成标准：

1. 亲手走一遍 `C 源文件 → 汇编文本 .s → 目标文件 .o → 可执行文件 → 运行输出` 的链路，而不是只看别人演示。
2. 能读懂并指出 `.s` 中的一个函数标签、一条调用指令、一条返回指令与关键运算指令（如 `mul`）。
3. 能用 `nm -m` 区分**已定义符号**与**未定义外部符号**，解释未定义符号为何不是错误。
4. 能用 `file` 与 `otool -L` 观察可执行文件格式、架构与动态库依赖，理解“平台相关”与“动态链接”。
5. 对比 `-O0` 与 `-O2` 的汇编，理解优化会改变表面形态而不应改变可观察语义；记录真实差异并提出可能原因。
6. 在 NOTES 中记录真实命令、真实输出与至少一条“预测 vs 观察”的差异/意外发现。

## 2. 环境与工具

- 本课程初始化时检测环境：macOS 26.5.2（Build 25F84）、Apple Silicon（arm64）、16 GiB 内存；Xcode Command Line Tools 可用；C 编译器为 Apple clang 21.0.0（`clang-2100.1.1.101`）。**以你当前机器的实际版本为准**；如果你换了机器/平台，在记录中注明。
- 工具：`clang`、`file`、`nm`、`otool`（macOS）；这些随 Xcode Command Line Tools 提供。终端用于执行命令。
- 前置知识：会 `cd`、`ls`、`cp`、`pwd`；会编辑/查看文本文件。**不要求**预会 C 或汇编；示例代码仅十几行，本文件有说明。
- 工作目录：本学习日目录 `daily/month-01/day-001/`。

实验开始前可以运行这些只读检查命令确认环境（不修改系统）：

```bash
pwd
clang --version
uname -m
sw_vers 2>/dev/null || true
file --version 2>/dev/null | head -1 || true
nm --version 2>&1 | head -1 || true   # 注：Apple nm 可能不识别 --version，报用法属正常，可跳过或改看 man nm
```

> 如果某条检查命令与你的平台不匹配，跳过并在 NOTES 中说明；不要为了“跑通”而安装大型软件或修改系统配置。

## 3. 实验准备

1. 确认你位于 `daily/month-01/day-001/` 目录（可从仓库根目录 `cd daily/month-01/day-001`）。
2. 阅读示例源码 [code/examples/hello_layers.c](code/examples/hello_layers.c)，把它**复制**到学习者目录，不直接修改示例：

   ```bash
   mkdir -p code/learner
   cp code/examples/hello_layers.c code/learner/hello_layers.c
   cd code/learner
   ```

3. 在 [NOTES.md](NOTES.md) 的 **A1. 学习前的预测** 中先写下你对以下问题的预测（不查资料，写错也没关系，它是重要诊断证据）：
   - 直接运行 `./hello_layers.c` 会怎样？为什么？
   - 运行 `clang -S` 后得到的 `.s` 文件能直接 `./` 运行吗？
   - `hello_layers.o` 里会包含 `printf` 的完整实现吗？为什么？
   - `-O2` 与 `-O0` 生成的汇编会完全一样吗？你预测哪里可能不同？
4. 准备好把每条命令的**真实终端输出**复制回 NOTES / 本文件第 7 节；不要只写“成功”。

> 分工说明：示例代码与命令步骤由导师准备；**复制、运行、观察、记录、分析、回答由学习者本人完成**。AI 不把命令输出代填进“学习者实际结果”。

## 4. 实验步骤（可执行命令 + 观察点）

> 以下所有命令都在 `code/learner/` 目录中执行（除非明确说明）。若某步失败或输出与预期不同，**先如实记下错误信息与命令**，再分析；失败记录不是丢脸，是真实诊断信息。

### 步骤 1｜编译并运行原始程序

```bash
clang -O0 -g -Wall -Wextra -std=c17 hello_layers.c -o hello_layers
./hello_layers
echo "exit status: $?"
```

**观察点**：

- 是否有编译器警告/错误？若有，逐字记录（示例使用标准 C 特性，不应有实质性警告；若你修改了源码则另论）。
- 输出的 `7^2 = 49` 来自哪里？是终端“执行了 C 源码”吗？
- `$?` 是程序退出状态（来自 `main` 的 `return 0`）。是什么使它能传回 Shell？

### 步骤 2｜生成汇编文本并定位关键标签与指令

```bash
clang -O0 -S -std=c17 hello_layers.c -o hello_layers.s
wc -l hello_layers.s
grep -nE '^_(square|main):|bl[[:space:]]|ret' hello_layers.s
```

如果 `grep` 没匹配到（不同编译器/架构输出可能不同），不要卡住：用编辑器/分页器打开 `hello_layers.s`，人工查找函数标签（在 macOS arm64 常见形如 `_square:`、`_main:`）以及 `bl`、`ret`、`mul` 指令，并记录你实际看到的文本。

**观察点**：

- 文件大小/行数；头部注释里是否有编译器版本、架构、目标平台信息？
- `_square:` 与 `_main:` 标签在哪里？哪个函数先出现？（这是布局问题，不是语言语义规定。）
- `_main` 中是否有 `bl _square` 与 `bl _printf`？它们分别代表什么？
- 尝试找到 `_square` 中的乘法指令（例如 `mul`）与 `ret`。把这几行原样贴到 NOTES 或本文件实际结果区。
- **重要**：`.s` 是文本；尝试理解 `bl _printf` 是“调用尚未在本文件定义的函数”，不是 `printf` 的机器码被复制到了这里。

### 步骤 3｜生成目标文件并观察格式、符号

```bash
clang -O0 -c -std=c17 hello_layers.c -o hello_layers.o
file hello_layers.o
nm -m hello_layers.o
```

可选：查看目标文件大小并与 `.s` 比较（`ls -l`），但注意字节数受路径/调试信息/工具版本影响。

**观察点**：

- `file` 显示什么格式与架构？（例如 Mach-O 64-bit object arm64；以实际为准。）
- `nm -m` 中 `_main`、`_square` 是什么属性？`_printf` 是什么属性？尝试用一句话区分“已定义符号”与“未定义外部符号”。
- 为什么 `_printf` 未定义却可以继续链接？谁负责在链接时解决它？
- 若 `nm -m` 报参数不支持（平台差异），记录现象并改用 `nm -g hello_layers.o` 或 `nm hello_layers.o`，注明实际命令。

### 步骤 4｜从目标文件手动链接、运行并查看依赖

```bash
clang hello_layers.o -o hello_layers_linked
./hello_layers_linked
echo "exit status: $?"
file hello_layers_linked
otool -L hello_layers_linked
```

**观察点**：

- 这一步命令的输入是 `.o` 而不是 `.c`：说明你调用的是链接器环节（`clang` 在这里作为驱动调用链接器），不是重新把 C 源码编译一遍。
- `file` 输出与 `.o` 有何不同？（对象文件 vs 可执行文件；格式与架构字段）
- `otool -L` 列出了哪些动态库？尝试找到 `libSystem` 及其版本信息（具体字符串随系统而异）。这能说明 `printf` 的实现来自哪里吗？
- 如果链接失败：记录完整错误信息（例如未找到链接器、架构不匹配等），再按第 10 节排查，不直接索要答案。

### 步骤 5｜对比 `-O2` 优化汇编（核心观察，不要跳过）

```bash
clang -O2 -S -std=c17 hello_layers.c -o hello_layers_O2.s
grep -nE '^_(square|main):|bl[[:space:]]|mul[[:space:]]|ret' hello_layers_O2.s
```

若匹配结果不理想，同样可人工查看文件，或使用 `diff -u hello_layers.s hello_layers_O2.s | less`（能看懂部分差异即可，不要求逐行理解全部汇编）。

**观察点**：

- `-O2` 的 `_main` 中还能看到 `bl _square` 吗？你实际观察到的现象是什么？
- `_square:` 标签还在吗？其内部指令与 `-O0` 有何不同？这符合“内联（inline）/优化改变表面代码”的解释吗？请用你的真实输出支持结论，不要照抄本文件或预检记录的猜测。
- 这能否说明 `-O2` 改变了 `square(n)` 的计算结果？你会如何用**实验**验证 `-O0` 与 `-O2` 程序输出一致（提示：分别运行并比较输出与退出状态）？
- 注意：优化后的汇编仍依赖平台/编译器版本；不同环境可能不完全相同，记录你自己的环境。

### 步骤 6｜（可选但推荐）观察预处理输出

```bash
clang -E -std=c17 hello_layers.c -o hello_layers.i
wc -l hello_layers.i
```

**观察点**：源文件只有十几行，为什么预处理输出有大量文本？`#include <stdio.h>` 做了什么？这解释了“头文件不是把库代码复制进程序”，而是引入声明等内容（真正实现仍在库中）。

### 步骤 7｜整理与保存真实证据

- 将实际执行的命令与关键输出（至少包括：运行输出、`.s` 关键指令片段、`nm -m` 的 `_main`/`_square`/`_printf` 行、`file` 的两种输出、`otool -L` 的库行、`-O2` 的差异观察）整理到 [NOTES.md](NOTES.md) 的 A3 区（原样记录）以及本文件第 7 节。
- 回答第 8 节至少 3 个分析问题（也可以全部回答；用你自己的话）。
- 编译产物（`hello_layers`、`hello_layers_linked`、`*.o`、`*.s` 等）留在 `code/learner/` 供本次查看即可，通常不提交 Git（受 `.gitignore` 与 Git 规则约束）；关键文本证据写进 NOTES/LAB。

## 5. 预期结果（概念层面）

> 以下是“正常情况下应看到什么”的概念性预期，帮助你知道该找什么；它**不是**你的实际输出，也**不是**可以直接抄进实验记录的答案。你所在环境的实际字符串/行号/指令数可能不同。

| 步骤 | 概念层面的预期 | 为什么（机制） |
| --- | --- | --- |
| 1 编译运行 | `clang` 生成可执行文件 `hello_layers`；`./hello_layers` 输出 `7^2 = 49`；退出状态为 0 | 运行库启动代码调用 `main`；`printf` 格式化了 `n` 与 `square(n)` 并由标准输出写出；`return 0` 成为进程退出状态 |
| 2 `-S` 汇编 | 文件中出现 `_square:`、`_main:` 标签；`_main` 中有对 `_square` 与 `_printf` 的调用指令（在 AArch64 上常见为 `bl`）；`_square` 内有乘法与 `ret` | C 函数被翻译为目标 ISA 汇编；函数名按平台 ABI 加前缀下划线；`bl` 是带链接的跳转（调用），`ret` 返回 |
| 3 `-c` 与 `nm -m` | `file` 显示目标文件（如 `Mach-O 64-bit object arm64`）；`nm -m` 中 `_main`、`_square` 为已定义外部符号；`_printf` 为未定义外部符号 `(undefined) external _printf` | 目标文件含机器码+符号表；`_printf` 的定义在系统库中，构建时尚未合并，由链接器/动态链接机制解决 |
| 4 手动链接与 `file`/`otool -L` | `clang hello_layers.o -o hello_layers_linked` 生成可执行文件且输出仍为 `7^2 = 49`；`file` 显示可执行文件（如 `Mach-O 64-bit executable arm64`）；`otool -L` 显示系统库依赖（如 `/usr/lib/libSystem.B.dylib` 与版本号） | 链接器合并目标文件并解析符号、生成可执行映像；可执行文件依赖系统动态库；运行时由 OS 加载器/动态链接器准备进程 |
| 5 `-O2` 汇编 | 汇编文本与 `-O0` 不同；很可能 `_square` 被内联，`_main` 中不再出现 `bl _square`；`_square` 标签可能仍存在但函数体极短，或调用点直接展开乘法 | 优化器可内联小函数、消除调用开销与冗余；源码调用语义仍保留（可观察输出一致）；具体形态依赖编译器版本、选项与目标 |
| 6 `-E` 预处理 | 输出行数远多于原文件，包含大量来自系统头文件的声明/定义文本 | `#include` 由预处理器展开头文件内容；它引入接口声明而不是整个库实现 |

> 对于步骤 2/5，具体寄存器名、指令数量、注释、标签顺序和小的优化形态差异会随 Apple clang 版本、优化选项、架构、SDK 版本变化；**不要因为你的输出与预期不完全一致就修改记录成“预期”**，而应如实记录并分析原因（可查 `man clang`/`clang --version`）。

## 6. 初始化环境预检记录（AI 验证，不是学习者实验结果）

> **性质声明**：以下记录来自 2026-12-15 项目初始化时，在临时目录对 `hello_layers.c` 示例做的环境可行性预检。它不是学习者的实验结果，也不得作为学习者完成 LAB 或考核的证据。学习者必须在自己的 `code/learner/` 中亲自执行并填写第 7 节；你的输出可能与这里的版本/字符串细节不同。

- **执行者/日期**：AI 导师（初始化环境验证），2026-12-15（本机时区 CST）。
- **环境**：macOS 26.5.2（Build 25F84），arm64（Apple Silicon），16 GiB 内存；Apple clang 21.0.0（`clang-2100.1.1.101`）；Xcode Command Line Tools `/Applications/Xcode.app/Contents/Developer` 可用；预检在独立临时目录进行，未向课程仓库写入编译产物。
- **被验证对象**：与 `code/examples/hello_layers.c` 相同的示例源码（`square` + `main`，`n = 7`，`printf("%d^2 = %d\n", n, square(n))`）。
- **实际执行的预检步骤与真实观察摘要**（摘要为预检时终端返回；不改写成学习者输出）：
  1. 用 `clang -O0` 编译并运行示例：程序退出正常，终端输出 `7^2 = 49`。
  2. 生成 `-O0` 汇编并查看：存在 `_square:` 与 `_main:` 标签；`_square` 内可见 `mul w0, w8, w9` 与 `ret`；`_main` 内可见对 `_square` 的 `bl _square`、对 `_printf` 的 `bl _printf` 以及 `ret`。
  3. 生成 `-O0` 目标文件 `hello_layers.o`：`file` 显示 Mach-O 目标文件信息（arm64）；`nm -m hello_layers.o` 可见 `_main`、`_square` 等已定义符号与 `(undefined) external _printf`。
  4. 用 `clang hello_layers.o -o hello_layers_linked` 链接并运行：输出仍为 `7^2 = 49`；`file` 显示 `Mach-O 64-bit executable arm64`；`otool -L hello_layers_linked` 列出 `/usr/lib/libSystem.B.dylib` 依赖（初始化预检中显示版本为 `current version 1356.0.0` 一类系统信息，具体随系统而异）。
  5. `-O2` 生成汇编对比：`_square` 标签仍存在，但函数体变为直接乘自身并返回（预检观察到 `mul w0, w0, w0`、`ret`）；`_main` 中不再出现 `bl _square` 调用（该调用被内联优化消除），其余程序仍正常输出。
- **预检结论（仅环境可行性）**：示例在当前 macOS arm64 + Apple clang 环境下可完成 LAB 001 的核心观察步骤；**不构成**对任何学习者能力、实验完成或考核通过的判断。
- **预检限制**：不同 macOS/Clang 版本、不同优化级别、是否开启调试信息（`-g`）等可能影响汇编细节与符号显示格式；学习者的记录以自己机器的真实输出为准。

## 7. 学习者的实际结果（由学习者运行后填写）

> **记录说明（2026-12-21 归档）**：以下步骤 1～5 的真实命令与输出均由学习者在 2026-12-18 于 `daily/month-01/day-001/code/learner/` 亲自执行并提供，由导师按终端记录转录（不改写数值/字符串）；分析题 Q1～Q5 由学习者作答、导师转录并记录补强，**未使用第 6 节 AI 预检内容代填**。可选步骤 6 本次未执行。

- **实际执行日期**：2026-12-18（步骤 1～5 命令与输出、A1 预测）；分析题回答与补强复述 2026-12-20、2026-12-21；起止时间未精确计时
- **实际学习耗时（本实验部分）**：未单独计时；学习者自报 Day 001 累计“两个多小时”，总归档按保守下限 120 分钟记录（详见 SUMMARY 第 6 节，不虚构分项）
- **本机环境实际版本（`clang --version`、`uname -m` 等）**：学习者 2026-12-16 D2 终端输出：`arm64`；Apple clang 21.0.0（`clang-2100.1.1.101`）；`Target: arm64-apple-darwin25.5.0`；`Thread model: posix`；`InstalledDir: /Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin`（导师转录）
- **步骤 1｜编译运行**（实际命令、警告/错误、真实输出与退出状态）：

  ```text
  $ clang -O0 -g -Wall -Wextra -std=c17 hello_layers.c -o hello_layers
  （无警告/错误输出）

  $ ./hello_layers
  7^2 = 49

  $ ls
  README.md         hello_layers      hello_layers.c    hello_layers.dSYM

  $ echo "exit status: $?"
  exit status: 0
  ```

  > 来源：学习者本人在 `daily/month-01/day-001/code/learner/` 执行并提供（2026-12-18），导师转录。编译无警告/错误；输出与退出状态为真实结果。
- **步骤 2｜`.s` 观察**（文件大小/行数；`_square:`、`_main:`、`bl`、`mul`、`ret` 的真实行摘录）：

  ```text
  $ clang -O0 -S -std=c17 hello_layers.c -o hello_layers.s
  （无输出）

  $ wc -l hello_layers.s
        58 hello_layers.s

  $ grep -nE '^_(square|main):|bl[[:space:]]|mul[[:space:]]|ret' hello_layers.s
  3:      .globl  _square                         ; -- Begin function square
  5:_square:                                ; @square
  13:     mul     w0, w8, w9
  15:     ret
  18:     .globl  _main                           ; -- Begin function main
  20:_main:                                  ; @main
  38:     bl      _square
  47:     bl      _printf
  51:     ret
  ```

  > 来源：学习者本人 2026-12-18 真实输出，导师转录。第一次 `grep` 命令丢失了模式中的 `|`，只显示 mul/ret 三行；重新完整执行后得到以上 9 行匹配。
- **步骤 3｜`.o` 与 `nm -m`**（`file` 真实输出；`_main`/`_square`/`_printf` 的真实符号行）：

  ```text
  $ clang -O0 -c -std=c17 hello_layers.c -o hello_layers.o
  （无输出）

  $ file hello_layers.o
  hello_layers.o: Mach-O 64-bit object arm64

  $ nm -m hello_layers.o
  000000000000001c (__TEXT,__text) external _main
                   (undefined) external _printf
  0000000000000000 (__TEXT,__text) external _square
  000000000000007c (__TEXT,__cstring) non-external l_.str
  0000000000000000 (__TEXT,__text) non-external ltmp0
  000000000000007c (__TEXT,__cstring) non-external ltmp1
  0000000000000088 (__LD,__compact_unwind) non-external ltmp2
  ```

  > 来源：学习者本人 2026-12-18 真实输出，导师转录。`file` 显示 Mach-O 64-bit object arm64；`nm -m` 显示 `_main`、`_square` 为已定义外部符号，`_printf` 为 `(undefined) external`。
- **步骤 4｜手动链接与 `file`/`otool -L`**（命令与输出；动态库真实行）：

  ```text
  $ clang hello_layers.o -o hello_layers_linked
  （无输出）

  $ ./hello_layers_linked
  7^2 = 49

  $ echo "exit status: $?"
  exit status: 0

  $ file hello_layers_linked
  hello_layers_linked: Mach-O 64-bit executable arm64

  $ otool -L hello_layers_linked
  hello_layers_linked:
          /usr/lib/libSystem.B.dylib (compatibility version 1.0.0, current version 1356.0.0)
  ```

  > 来源：学习者本人 2026-12-18 真实输出，导师转录。`.o` 链接为可执行文件成功；输出与退出状态同原始构建；`file` 显示 Mach-O executable arm64；`otool -L` 显示动态库依赖 `/usr/lib/libSystem.B.dylib` 及版本信息。
- **步骤 5｜`-O2` 对比**（`grep`/人工查看的真实摘录；`-O0` vs `-O2` 的差异；你如何验证程序行为一致）：

  ```text
  $ clang -O2 -S -std=c17 hello_layers.c -o hello_layers_O2.s
  （无输出）

  $ grep -nE '^_(square|main):|bl[[:space:]]|mul[[:space:]]|ret' hello_layers_O2.s
  3:      .globl  _square                         ; -- Begin function square
  5:_square:                                ; @square
  8:      mul     w0, w0, w0
  9:      ret
  12:     .globl  _main                           ; -- Begin function main
  14:_main:                                  ; @main
  30:     bl      _printf
  34:     ret

  $ clang -O2 -std=c17 hello_layers.c -o hello_layers_O2
  （无输出）

  $ ./hello_layers_O2
  7^2 = 49

  $ echo "exit status: $?"
  exit status: 0
  ```

  > 来源：学习者本人 2026-12-18 真实输出，导师转录。`-O2` 的 `_main` 中没有 `bl _square`；`_square` 仍存在但函数体为 `mul w0, w0, w0` + `ret`；`-O2` 程序输出与退出状态和 `-O0` 一致。
- **步骤 6｜（可选）预处理**：本次未执行（可选步骤，不影响 LAB 核心完成标准）。如后续需要，可运行 `clang -E -std=c17 hello_layers.c -o hello_layers.i` 与 `wc -l hello_layers.i`，并把真实输出补入 NOTES。
- **与预期不一致/意外的现象**：
  - A1 预测 `.s` 不能直接运行、`.o` 不包含 `printf` 的完整实现、`-O2` 汇编不会与 `-O0` 完全相同；这些预测与实际观察一致。预测中不确定 `_printf` 在 `nm -m` 的状态，实际看到 `(undefined) external _printf`；预测 `-O2` 可能内联，实际 `_main` 中 `bl _square` 消失、`_square` 变为 `mul w0, w0, w0`。
  - 第一次 `grep` 因模式中的 `|` 丢失，未匹配标签与 `bl` 行；重新执行后得到完整输出，详见下方错误记录。
- **遇到的错误与修正过程**（错误信息 → 假设 → 验证 → 根因 → 修正）：
  - 第一次 `grep` 只返回 `mul` 与 `ret` 三行，未匹配标签与 `bl` 行；终端回显显示实际执行的模式中 `^_(square|main):` 后缺少 `|`。假设是命令复制/输入时丢失了 `|`；重新完整输入同一条 `grep` 命令后匹配到 3/5/13/15/18/20/38/47/51 行，确认根因是模式字符丢失并修正。真实 `clang`/`wc` 步骤本身未报错。
- **分析问题回答**（学习者真实作答，导师转录；至少 3 题）：

  - **第 1 题（`.s` 到输出）**：学习者回答：`.s` 不是最终可执行程序；还缺少 `.s → .o`（汇编器汇编为目标文件）、`.o → Mach-O 可执行文件`（链接器链接）、可执行文件 → 加载执行（加载器与动态链接器加载运行），以及 CPU 取指令 → 译码 → 执行 → 程序计数器取下条指令或跳转 → 重复执行 → 完成。导师补充：顺序与参与者基本正确；“译指令”应为“译码”；`Mach-O` 拼写应为 Mach-O；`.o` 是目标文件，链接后才生成可执行文件。
  - **第 2 题（未定义符号）**：`_printf` 的完整属性是 `(undefined) external _printf`；与 `_main`、`_square` 的已定义 `external` 行关键不同是它为 `undefined`。学习者的理解：它被标记为 undefined 符号，`external` 表明符号来自外部模块、可能需要重定位，因为在该 `.o` 中没有定义地址。导师补充：`.o` 中未定义所以无定义地址；重定位信息供链接器修正引用；`_printf` 最终由系统库提供，构建时链接器记录依赖，启动时 `dyld` 完成运行时绑定。
  - **第 3 题（调用与返回）**：学习者回答：`bl _square` 对应 C 代码的 `square(7)`，`ret` 对应 `return x * x;`；调用 `square` 后 CPU 能回到 `main` 继续执行 `printf`，是因为有寄存器存储了函数调用前的地址，`square` 返回后程序计数器指向该存储地址的下一条指令。导师补充：`mul` 负责计算 `x*x`，`ret` 负责控制返回，不是单独完成 `return` 表达式；`bl` 把**调用指令之后那条指令的地址**保存到链接寄存器，`ret` 把 PC 设为该保存地址，因此返回后执行的是 `printf` 调用，不需要再额外加“下一条”。
  - **第 4 题（`-O2` 差异）**：`-O2` 的 `_main` 中看不到 `bl _square`；`_square` 内部从 `-O0` 的 `mul w0, w8, w9` / `ret` 变为 `mul w0, w0, w0` / `ret`。`-O0` 与 `-O2` 的运行输出和退出状态一致，说明优化改变了指令形态但不影响可观察语义；学习者通过两次运行输出相同来验证。学习者认为不能据此说“没有调用 `square`”，因为 `_square` 标签还在。导师补充：结论正确，但更关键的理由是源码中的调用被**内联**为直接计算；`_square` 标签是否保留取决于链接可见性与优化，标签存在本身不能证明调用发生。
  - **第 5 题（`printf` 来源与时机）**：学习者回答：`printf` 的代码由动态库负责，`otool -L` 显示 `/usr/lib/libSystem.B.dylib`（compatibility 1.0.0, current 1356.0.0）；学习者最初认为它在“链接时加载/绑定”。导师纠正：构建时链接器只记录动态库依赖与外部符号引用/绑定安排，**不会把动态库加载进进程**；实际加载、映射与符号绑定发生在程序启动/运行期，由 OS 加载器与 `dyld` 完成。学习者随后复述：依赖是在运行时加载/绑定；链接器只记录动态库依赖和外部符号引用/绑定安排，运行时加载器与 `dyld` 才真正加载、映射和绑定。`printf` 是用户态库函数，负责格式化与缓冲；触发刷新时通过系统调用进入内核，内核执行实际写出，CPU 执行内核代码并把数据送到终端/设备。

   - **第 6～8 题**：本次未单独作答（非必须；涉及的可执行文件与进程区别、平台迁移、故障层次定位已在核心题 C1/C3 与 Q1/Q5 中部分覆盖，后续复习/选做可继续）。**评估：核心步骤 1～5 与分析题 Q1～Q5 真实完成，LAB 001 达到核心完成标准；可选步骤 6 未执行。**

## 8. 需要观察的现象与分析问题（由学习者独立作答；本文件不附答案）

回答时尽量引用你的真实输出（例如哪一行符号/哪条指令）作为证据。可以先写下自己的解释，再请导师追问或反馈；不要直接索要标准答案。

1. **`.s` 是最终可执行程序吗？** 从 `hello_layers.s` 到终端输出 `7^2 = 49`，还缺少哪些步骤？按顺序写出每个步骤的参与者（工具/OS/CPU）和产物或作用。
2. **未定义符号的意义**：在你的 `nm -m hello_layers.o` 输出中，`_main`、`_square`、`_printf` 分别是什么性质？解释“未定义外部符号”在链接时会发生什么，以及为什么它不算编译错误。
3. **调用与返回**：在你的 `.s` 文件中找到 `_main` 对 `_square` 的调用与 `_square` 的返回。用 C 代码的行为解释 `bl`/`ret`（或你实际架构上的等价指令）做了什么；为什么调用后 CPU 还能回到 `main` 继续执行 `printf`？
4. **`-O2` 的差异**：你实际观察到 `-O0` 与 `-O2` 汇编有哪些不同？如果 `_main` 中找不到 `bl _square`，这是否意味着程序不再计算 `square(7)`？你会怎样验证两种构建的输出一致？
5. **谁负责 `printf` 的代码？** 结合 `nm -m hello_layers.o` 与 `otool -L hello_layers_linked`，解释 `printf` 的实现来自哪里、何时被加载/绑定（链接时还是运行时）。`printf` 与系统调用是什么关系？
6. **可执行文件与进程**：`file hello_layers_linked` 的结果说明了什么？这个磁盘文件与运行它的进程有何区别？为什么可以同时运行多个 `./hello_layers_linked` 进程？
7. **平台相关性**：把今天实验中的命令或输出迁移到 Linux 或另一架构，哪些地方会变（文件格式、符号显示、工具、动态库、汇编指令）？哪些概念（如存储程序、编译→汇编→链接→加载、系统调用）仍然成立？
8. **从现象定位层次**：假设一位同学说“我把 `hello_layers.c` 改了却报错：某个符号重复定义/找不到库/运行崩溃/输出顺序与预期不同”。分别判断这些现象最可能发生在哪个阶段（编译/汇编/链接/加载/运行/库缓冲），并说明下一步该看什么证据。

## 9. 验证方法（如何证明不是偶然或抄预期）

- **可复现性**：记录你实际运行的命令（含选项与编译器版本），重新运行关键命令，确认输出一致或解释差异来源。
- **预测与对照**：`-O0` 与 `-O2` 分别运行并比较标准输出与退出状态；预处理输出与 `.s` 对照；`.o` 与可执行文件 `file`/符号/依赖对照。
- **负向观察（可选，不修改示例文件）**：思考如果缺少 `main`、或调用未声明函数、或架构不匹配，会在哪个阶段由谁报错；不要为了“实验”破坏系统文件或其它目录。
- **不把 AI 预检当自己的结果**：你的 NOTES/LAB 实际结果应包含你当前环境的真实字符串（例如你自己 `clang --version` 的实际输出与汇编片段），而不是照抄第 6 节。

## 10. 常见错误（现象 → 可能原因 → 检查方向）

| 现象 | 可能原因 | 先检查什么（方向，不直接给答案） |
| --- | --- | --- |
| `No such file or directory: hello_layers.c` | 不在 `code/learner/` 或没复制示例 | `pwd`、`ls`；确认复制命令与当前目录路径 |
| `xcrun: error` / `clang: command not found` | Xcode Command Line Tools 未正确配置/未安装 | `xcode-select -p`、`clang --version`；本课程初始化时检测到工具可用；若换机导致缺失，向学习者说明后再决定如何安装，不擅自 `sudo` 或修改系统 |
| 找不到 `otool`/`nm` | 非 macOS 或工具链路径问题 | 记录 `uname -s`；Linux 可对应尝试 `readelf`/`ldd`/`objdump` 并在记录中注明平台差异 |
| `nm -m` 报用法/选项错误 | Apple nm 与 GNU nm 参数不同 | 先 `man nm` 或 `nm` 查看本机可用选项；记录实际可用命令，不伪造输出 |
| `clang: error: no input files` 或 `-o` 写错 | 命令拼写/文件名错误 | 逐字核对命令与 `ls` 输出 |
| `ld: symbol(s) not found` | 链接阶段缺少定义或源文件未编译进去 | 看完整错误信息中的符号名；确认 `.o` 包含预期符号；区分这是链接期错误而非语法错误 |
| `cannot execute binary file` / 格式错误 | 在错误架构/平台运行二进制，或工作目录/文件类型不对 | `file` 查看格式与架构；`uname -m`；确认没有把 `.s`/`.o` 当可执行文件运行 |
| `permission denied` 运行 `./hello_layers` | 可执行位缺失或文件不可执行 | `ls -l` 查看权限；检查 `clang` 是否真的成功生成（错误时可能没产物） |
| `-O2` 的 `.s` 看起来完全不同 | 优化导致内联/消除/指令选择变化，属预期现象 | 先确认程序输出是否仍正确；对比标签与调用；参考概念解释而不是假设程序坏了 |
| `grep` 没有匹配 | 架构/版本不同导致指令助记符或标签前缀不同 | 人工打开 `.s` 找函数名；用 `grep -n "square"` 或查看文件开头架构信息；记录真实架构 |

## 11. 扩展实验（选做，不计入默认 60 分钟）

1. **优化级别对比**：分别用 `-O1`、`-O2`、`-O3`、`-Os` 生成汇编（不改程序），记录你观察到的差异并预测哪些是内联/循环/展开相关；选一个你能解释的差异写进 NOTES。注意不要求逐一理解所有指令。
2. **反汇编与调试信息**：在 `-g` 基础上尝试 `otool -tV hello_layers`（或等价的反汇编命令，按本机可用工具为准），观察反汇编结果与 `.s` 的对应关系；记录工具输出片段（如果命令/选项不可用，记录真实情况，不编造）。
3. **最小改动实验**：在 `code/learner/` 复制一份自己的小变体（例如加入一个 `int cube(int x)` 或在 `main` 中多次调用 `square`），重新 `-S` 观察新函数标签与调用；用自己写的 C 代码解释新增的标签/指令。这属于自主实验，不是考核题。
4. **预处理头文件来源（只读观察）**：在 `hello_layers.i` 中查找 `printf` 的声明来自哪个系统头文件路径（不同 SDK 路径不同），理解“声明与实现分离”。
5. **平台迁移思考**：如果你有可用的 Linux 环境（本机 Docker 仅检测到 CLI，未验证守护进程，不在今天强制要求），可对比 ELF 可执行文件与 Mach-O 的概念对应；没有也没关系，后续课程再接触。

> 实验结束时，请回到 [README.md](README.md) 任务清单勾选你真实完成的项目，并在 [NOTES.md](NOTES.md) 写清疑问与预测/观察差异。不要把本文件的“预期结果”或“初始化预检记录”复制成“学习者实际结果”。
