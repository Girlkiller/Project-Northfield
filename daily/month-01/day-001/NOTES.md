# Day 001 · 计算机系统全景：一行代码的旅程 — 学习笔记（NOTES）

> 学习日：Day 001（`day-001`）｜ 对应知识点：`CS-ARCH-001`
>
> **本文件严格区分三类内容**，不得混写或由 AI 冒充：
>
> - **A. 学习者原始笔记**：由学习者本人在聊天/终端作答或填写，A1/A3/A4/A5 由导师如实转录并标注（A2 未单独手写，已说明）。
> - **B. AI 整理笔记**：课程进行中/结束后经学习者确认，由导师整理并**明确标注“由 AI 整理”**，不是学习者独立成果。
> - **C. AI 补充内容**：导师预先准备的术语卡与背景，帮助预习/查阅，**不计入掌握证据**。

---

## A. 学习者原始笔记（由学习者本人填写）

> 2026-12-21 归档说明：本区 A1/A3/A4/A5 由导师依据学习者本人在聊天/终端提供的原话与真实输出转录（已标注“导师转录”，未改写观点）；A2 学习者未单独手写整段总结（见 A2 说明）。原始证据与考核回答另见 [LAB.md](LAB.md) 第 7 节与 [ASSESSMENT.md](ASSESSMENT.md)。

### A1. 学习前的预测（LAB 开始前先写）

> 记录日期：2026-12-18。以下为学习者在聊天中的原话，由导师转录到本区（未改写观点）；用于保留实验前真实预测，之后与观察结果对照。

- 直接运行 `./hello_layers.c` 我预计会发生什么？依据是什么？

  - 我的预测：直接运行 `./hello_layers.c` 会报错
  - 我的依据：因为它不是可执行文件

- `clang -S` 生成的 `.s` 文件能直接 `./` 运行吗？为什么？

  - 我的预测与理由：也不能直接 `./` 运行，因为它依然不是可执行文件

- `hello_layers.o` 中会包含 `printf` 的完整实现吗？我预计 `nm -m` 中 `_printf` 会是什么状态？为什么？

  - 我的预测与理由：不会包含 `printf` 的完整实现，因为这个只是用户态的外部方法引用，没有定义，只有在链接的时候才会根据这个外部引用找到动态库里的实现链接。`nm -m` 中 `_printf` 会是什么状态我不知道，因为我不知道 `nm -m` 是什么，我猜估计是一个汇编符号

- `-O2` 与 `-O0` 的汇编会完全一样吗？我预测哪里可能不同（如果不确定，写“不知道，观察后补充”）？

  - 我的预测：`-O2` 和 `-O0` 的汇编肯定不会完全一样，它们代表的优化级别不同，一般对于函数内部临时变量之类的可能会省略，或有些指令的顺序可能会调整，有些函数可能会被优化成内联级别

### A2. 用自己的话解释（不看资料）

> 状态（2026-12-21）：学习者**未在 A2 单独手写**整段总结；为避免 AI 冒充学习者原话，本区不代填“学习者原始笔记”。学习者的独立解释原文见 [ASSESSMENT.md](ASSESSMENT.md) C1/C3 与 [LAB.md](LAB.md) 第 7 节分析题回答；导师整理的要点见本文件 **B. AI 整理笔记**（明确标注非学习者独立成果）。

- 今天我理解的核心机制（“一行 C 代码的旅程”）：
  - 未在 A2 单独手写；见 ASSESSMENT C1/C3。
- 我能画出的图/流程（文字描述或 ASCII）：
  - 未在 A2 单独手写；见 ASSESSMENT C1 与 LAB Q1。
- 五大部分与存储程序如何帮助我理解 CPU 执行过程：
  - 未在 A2 单独手写；核心讲解检查点与 C1/C3 中有相关回答。
- 编译器、汇编器、链接器、加载器、OS、CPU 这一次我分别怎么区分：
  - 未在 A2 单独手写；见 ASSESSMENT C1、C3-a 与 LAB Q1/Q2/Q5。
- 我仍不确定的地方：
  - 见下方 A4 疑问区（C4 原话转录），例如 CPython bytecode 与 JIT、C 跨平台含义、`printf` 格式与缓冲、跨层调用开销、可执行文件中的代码与数据等。

### A3. 实验原始观察与命令（原样记录，不改写为“理想结果”）

> 记录本机环境、精确命令（含选项）与真实输出。可直接粘贴终端文本；若输出很长，粘贴关键片段并注明完整输出所在位置。**不要复制 LAB 第 5 节预期或第 6 节 AI 预检记录当作自己的结果。**

- 实际日期/开始时间与结束时间（用于计算真实实验用时）：

  - 实际执行日期：2026-12-18（LAB 步骤 1～5 真实命令与输出）；分析题回答与后续补强/复述发生在 2026-12-20、2026-12-21；各次起止时间未精确计时（不估算分项用时），总时长见 SUMMARY 与 SESSION_LOG。

- 环境真实输出（`uname -m`、`clang --version`、`pwd` 等）：

  ```text
  （学习者于 2026-12-16 D2 提供的终端输出，导师转录）

  $ uname -m
  arm64

  $ clang --version
  Apple clang version 21.0.0 (clang-2100.1.1.101)
  Target: arm64-apple-darwin25.5.0
  Thread model: posix
  InstalledDir: /Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin
  ```

- 步骤 1（编译并运行原始程序）的实际命令与输出：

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

  > 导师注：以上命令与输出由学习者在自己的终端执行并提供；编译无警告/错误，程序输出 `7^2 = 49`，退出状态为 0。所处目录由终端提示符显示为 `.../daily/month-01/day-001/code/learner/`。

- 步骤 2（生成 `.s` 并定位标签/指令）的实际命令、行数与关键片段：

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

  > 导师注：以上为学习者 2026-12-18 本机真实输出；`.s` 共 58 行，包含 `_square:`、`_main:` 标签，`mul w0, w8, w9`，`bl _square`、`bl _printf` 与 `ret`。第一次 `grep` 因模式中的 `|` 丢失只输出了 `mul`/`ret` 三行，完整重跑后得到以上输出（见 A5 与 LAB 第 7 节错误记录）。

- 步骤 3（生成 `.o`、`file`、`nm -m`）的实际命令与输出：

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

  > 导师注：以上为学习者 2026-12-18 本机真实输出。`_main`、`_square` 为已定义外部符号；`_printf` 为 `(undefined) external`；此外还有编译器/汇编器生成的局部符号 `l_.str`、`ltmp0`、`ltmp1`、`ltmp2`。

- 步骤 4（从 `.o` 手动链接、运行、`file`、`otool -L`）的实际命令与输出：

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

  > 导师注：以上为学习者 2026-12-18 本机真实输出。链接成功、运行输出 `7^2 = 49`、退出状态 0；`file` 显示 `Mach-O 64-bit executable arm64`；`otool -L` 列出动态库依赖 `/usr/lib/libSystem.B.dylib`（compatibility 1.0.0 / current 1356.0.0）。

- 步骤 5（`-O2` 对比）的实际命令与真实差异摘录；验证 `-O0` 与 `-O2` 输出一致的命令与结果：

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

  > 导师注：以上为学习者 2026-12-18 本机真实输出。`-O2` 的 `_main` 中不再出现 `bl _square`；`_square` 函数体变为 `mul w0, w0, w0` + `ret`；`_main` 仍调用 `_printf`。`-O2` 程序输出仍为 `7^2 = 49`，退出状态 0，与 `-O0` 可观察行为一致。

- 步骤 6（可选，预处理输出）的实际结果：

  ```text
  （本次未执行：可选步骤，不影响 LAB 核心完成标准；后续可在 code/learner/ 选做 clang -E -std=c17 hello_layers.c -o hello_layers.i 与 wc -l hello_layers.i，并将真实输出补入 NOTES。）
  ```

- 与预测不一致之处 / 意外发现（至少写一条有证据的比较）：

  - 预测（A1）：直接运行 `.c` 或 `.s` 不能运行（不是可执行文件）；`.o` 不包含 `printf` 完整实现；`-O2` 与 `-O0` 汇编不会完全一样，可能内联或调整指令。
  - 实际观察：`clang` 步骤 1～5 按预期成功；`file hello_layers.o` 为 `Mach-O 64-bit object arm64`，链接后为 `Mach-O 64-bit executable arm64`；`nm -m` 中 `_printf` 为 `(undefined) external _printf`；`-O2` 后 `_main` 中出现 `bl _printf` 但**没有** `bl _square`，`_square` 变为 `mul w0, w0, w0`/`ret`；`-O0` 与 `-O2` 运行都输出 `7^2 = 49`、退出状态均为 0。
  - 我的解释/待验证问题：预测方向得到实验支持；`_printf` 的未定义状态在链接时由链接器安排、运行时由 `dyld` 绑定（初答“链接时加载”有误，经导师纠正如 A5 所示）；`-O2` 的 `bl _square` 消失与内联优化一致，而不是程序不再计算，已通过运行验证。第一次 `grep` 丢 `|` 的操作错误也经重跑验证（见 A5）。

### A4. 我的疑问

> 2026-12-21 学习者回答 C4 时提出，由导师按聊天原话转录。作为后续复习/学习种子。

- python 是不是有 JIT 和解释执行两种结合的？如果有的话是怎么结合的，怎么在已经编译好的 bytecode 执行的时候又混入 JIT 编译的 CPU 指令？
- CPython 编译的 bytecode 是二进制，CPython 程序是如何识别和执行的，它们又是如何最终转化成 CPU 的指令的？
- C 语言是需要编译成目标 ISA 机器码，但为什么有时候又能听到 C 语言是跨平台的？
- `printf` 在用户态执行的时候会格式化参数，到底是怎么格式化的？支持什么样的格式？这些格式是如何定义以及在哪里定义的？
- 存储的缓冲区又是什么，在哪里，什么时候才算满了？为什么满了就会触发系统调用？
- 输出延迟属于用户态标准库缓冲刷新问题，这个到底是怎么发生的？发生了的话系统是会卡死吗？
- 除了 I/O 频繁引起的性能瓶颈，跨层调用太多也会是怎么导致的？根本原因是什么？
- 编译好的可执行文件里存储的是 CPU 的 ISA 指令吗？数据也是以指令的方式存储的？因为 CPU 都是执行指令。

### A5. 我犯的错误与修正

> 以下由导师依据学习者真实终端操作、D3/C1/C3 与 LAB 问答记录整理（保留原始错误与修正证据，不事后抹掉）。

| 序号 | 错误现象（原始报错/错误理解） | 我的假设 | 如何验证 | 根因 | 修正/正确理解 | 如何避免再次发生 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 第一次 `grep` 只输出 `mul`/`ret` 三行，未匹配到 `_square:`、`_main:` 标签和 `bl` 行；终端回显显示实际命令中 `^_(square|main):` 后缺少 `|`，模式变成了 `^_(square|main):bl[[:space:]]` | 可能是命令复制/输入时丢了 `|`，导致标签与 `bl` 不在匹配模式中 | 重新完整输入 `grep -nE '^_(square|main):|bl[[:space:]]|mul[[:space:]]|ret' hello_layers.s` | 初次执行的命令中 `|` 丢失（对比两次终端回显可见），模式不再匹配标签行与 `bl` 行 | 修正命令后匹配到 3/5/13/15/18/20/38/47/51 行 | 运行前核对终端回显的引号与完整模式；必要时拆成简单 `grep` 命令 |
| 2 | 看到 `file hello_layers.o` 输出 `Mach-O 64-bit object arm64` 后，我把它说成“Mach-O 可执行文件” | 误把 `object` 当成一般二进制程序 | 对照 `file` 输出字段（`object` vs 后续链接后的 `executable`）与链接步骤 | `.o` 是**目标文件（object file）**，不是可执行文件；其中 `_printf` 尚未解析、待重定位；经链接器处理后才会生成 Mach-O executable | 步骤 4 将从 `.o` 链接生成 `hello_layers_linked` 并再次用 `file` 对照；后 C3-a 也能正确区分 | 读 `file` 输出时逐词确认文件类型：object / executable / dylib 等，不只看 Mach-O 与架构 |
| 3 | 诊断 D3 时回答 `.s` 可以当程序直接运行（“100% 确定”） | 把汇编文本当成可直接运行的程序 | 核心讲解与 LAB 步骤 1～4：`.s` 需经汇编器生成 `.o`，再由链接器生成可执行文件，运行时由加载器/`dyld` 建立进程 | `.s` 是目标 ISA 汇编文本，不是可执行映像；CPU 只执行加载到进程中的机器码 | 重跑 LAB 并用 `file`/`nm`/`otool -L` 观察；C3-a 中正确说明 `.s → .o → 可执行文件 → 进程` | 遇到“文件能否直接运行”先查 `file` 与文件类型、构建阶段产物 |
| 4 | C1/LAB Q3：把 `bl`/`ret` 说成“PC 指向 `_square` 时通过 `bl` 调用”“保存 `_square` 下一条指令到指令链接器”，`ret` 后“指向存储地址的下一条指令” | 混淆调用指令位置、返回地址内容与寄存器名称 | 导师按原理纠正后做变式复测（2026-12-20）：LR 保存什么、`ret` 使 PC 变成什么、返回到哪条指令 | `bl` 位于 `_main`，执行时 PC 指向 `bl`；它把 `bl` 之后下一条指令地址保存到链接寄存器（LR），再把 PC 设为 `_square`；`ret` 把 PC 设为 LR 中地址 | 复测独立正确；“指令链接器”应为链接寄存器（Link Register）；见 ASSESSMENT C1 | 解释控制流时明确“当前 PC 指向哪条指令、谁保存返回地址、返回到哪”；用指令序列追踪 |
| 5 | LAB Q5/C2：认为动态库在“链接时加载/绑定” | 把构建期链接器与运行期加载器/`dyld` 职责混在一起 | 对照 `nm -m` 的 `(undefined) external _printf` 与 `otool -L` 的 `/usr/lib/libSystem.B.dylib` 依赖；导师解释后复述 | 链接器在构建时只记录动态库依赖、外部符号引用与绑定安排；真正加载映射与符号绑定在程序启动/运行期由 OS 加载器与 `dyld` 完成 | 学习者随后复述正确（运行时加载/绑定）；见 ASSESSMENT C2 与 WK-002/ERR-003 | 解释工具链时先问“构建期还是加载/运行期？参与者是谁？” |
| 6 | C3-b 初答称“不同平台 CPython 程序编译成对应 bytecode”；C3-d(iv) 把输出延迟/非法内存访问归因于动态链接器 | 未区分 bytecode 与解释器的平台相关性；把库缓冲/内存保护问题归到不相关层 | 补强短复测（2026-12-21）与 AOT vs 解释执行权衡补充；对照 C3-d 的构建/运行期与库/内核分层 | bytecode 通常平台无关（依赖实现/版本），平台相关的是对应平台编译的 CPython 解释器程序；输出延迟首先是用户态标准库缓冲/刷新策略，非法内存访问是运行期内存保护/信号（如 SIGSEGV）问题，不是动态链接器 | 短复测纠正 bytecode/解释器关系、故障层次归因；补充 AOT vs 解释执行权衡；见 ASSESSMENT C3 | 迁移解释前先列清“谁在哪个时期做什么、依赖什么”；故障题同时写“判断依据 + 下一步证据” |

- 我修正过的一个原有理解误区（学习前 vs 学习后）：
  - 学习前我以为：`.s` 汇编文件可以当程序直接运行；`bl`/`ret` 只是跳转与返回，返回地址与 LR 的细节不清楚；动态库可能是在链接时被加载进来。
  - 学习后我理解为：`.s` 是汇编文本，要经汇编器→链接器→加载器/`dyld` 才能成为进程中的机器码；`bl` 把返回地址存入 LR 并跳转，`ret` 用 LR 恢复 PC；链接器只在构建期记录依赖与符号安排，动态库在运行时由加载器/`dyld` 映射并绑定。
  - 依据/证据：LAB 步骤 1～5 真实输出（`file`、`nm -m`、`otool -L`、`-O2` 对比）；C1 补强复测（2026-12-20）；C2/LAB Q5 复述；C3-a/C3-b 补强短复测（2026-12-21）；详见 ASSESSMENT 与 LAB 第 7 节。

### A6. 首次间隔复习中的补充实验（2026-12-26，导师按学习者提供的源码与终端输出转录）

> 2026-12-26 首次间隔复习中，学习者针对 Q4“输出缓冲/刷新”自行编写并运行 `code/learner/buf.c`。以下源码与终端输出为学习者实际提供，导师转录；原始错误预测、实测纠正与状态更新见 `state/SESSION_LOG.md` S-002、[ASSESSMENT.md](ASSESSMENT.md) 第 7 节与 `profile/MISTAKES.md` ERR-005/ERR-006。

- 学习者源码（`buf.c` 实际内容）：

  ```c
  #include <stdio.h>
  #include <unistd.h>

  // setvbuf(stdout, NULL, _IONBF, 0);
  int main(void) {
      printf("A\n");
      fflush(stdout);
      sleep(10);
      printf("B\n");
      return 0;
  }
  ```

- 学习者实际命令与输出（2026-12-26）：

  ```text
  $ clang -Wall -Wextra buf.c -o buf
  $ ./buf > out.txt &
  sleep 1
  ls -l out.txt
  cat out.txt
  wait
  ls -l out.txt
  cat out.txt
  [1] 33725
  -rw-r--r--@ 1 fengqiu  staff  2 Dec 26 21:35 out.txt
  A
  [1]  + 33725 done       ./buf > out.txt
  -rw-r--r--@ 1 fengqiu  staff  4 Dec 26 21:35 out.txt
  A
  B
  ```

- 真实观察结论（导师注）：进程仍在 `sleep(10)` 时，`out.txt` 已有 2 字节且内容为 `A`；进程退出后变为 4 字节，内容为 `A`、`B`。这支持：`fflush(stdout)` 在重定向到文件时也会把用户态缓冲中的数据交给操作系统写出，而不是等到进程退出；`B` 在 10 秒后执行第二个 `printf` 并退出时才写出。注意 `fflush` 不等于 `fsync` 的“强制落盘”。

---

## B. AI 整理笔记

> **状态**：2026-12-21 由导师依据学习者真实回答与实验记录整理，供复习使用；**本节为 AI 整理，不是学习者独立成果，不单独作为掌握等级证据**。
>
> - 整理者：AI 导师（Mentor/Teacher 角色）
> - 原始来源：学习者 [ASSESSMENT.md](ASSESSMENT.md) C1/C3 原话、[LAB.md](LAB.md) 第 7 节真实输出与 Q1～Q5、[NOTES.md](NOTES.md) A1/A3/A4/A5
> - 是否经学习者确认：未在本次会话中逐条复核；如有出入以 A 区与原始问答为准
> - 明确声明：**本节为 AI 整理，不是学习者独立成果；原始错误与补强复测保留在 ASSESSMENT/LAB/A5。**

### B1. 一行 C 代码的旅程（构建期 vs 运行期）

- **构建期**：`hello_layers.c` →（预处理器/编译器，本机 Apple clang）→ `hello_layers.s`（目标 ISA 汇编文本）→（汇编器）→ `hello_layers.o`（Mach-O object，含机器码、符号表、重定位信息；`_main`/`_square` 已定义，`_printf` 为 `(undefined) external`）→（链接器）→ `hello_layers_linked`（Mach-O executable，记录动态库依赖 `/usr/lib/libSystem.B.dylib`；链接器不把动态库加载进当前进程）。
- **加载/运行期**：OS 接收 Shell 请求创建进程，加载器/`dyld` 把可执行文件与所需动态库映射进地址空间并完成绑定，设置入口与栈后交给 CPU；CPU 由 PC 驱动循环取指—译码—执行—更新 PC；`main` 中 `bl _square`/`ret` 通过 LR 完成调用返回；`printf` 在用户态格式化并写入缓冲，刷新时触发系统调用进入内核，由内核把字节送到终端/设备；`main` 返回后经运行库退出并回收进程。
- **本机真实证据**：`file` object vs executable；`nm -m` 符号属性；`otool -L` 依赖行；`-O2` 中 `_main` 无 `bl _square` 且 `_square` 变为 `mul w0, w0, w0`/`ret`；`-O0`/`-O2` 运行输出均为 `7^2 = 49`、退出状态 0。详见 LAB 第 7 节。

### B2. 易错区分（来自本次真实误区，供主动回忆）

- `bl` 位于 `_main`，保存 **`bl` 之后下一条指令地址**到**链接寄存器 LR**（不是“指令链接器”、不是 `_square` 内部下一条）；`ret` 使 PC 变成 LR 中的地址。
- 链接器（构建期，记录依赖/解析符号/重定位）≠ 加载器/`dyld`（运行期，映射动态库、绑定符号）。
- `.o` 目标文件 ≠ 可执行文件；可执行文件（磁盘映像）≠ 进程（加载后的运行实例）。
- `printf` 是用户态运行库函数（格式化+缓冲），不是内核里的系统调用；系统调用是刷新/写出时进入内核的受控接口。
- 解释执行/JIT：平台相关的是解释器程序；bytecode 可平台无关；JIT 运行时生成的机器码必须符合当前 ISA，因此不矛盾；AOT/解释/JIT 各有启动、峰值性能、内存/预热与可移植性权衡。
- 故障定位：输出迟迟不出现先看用户态缓冲/刷新策略；非法内存访问是运行期内存保护/信号问题（如 SIGSEGV），不是动态链接器。
- 性能直觉：先分层并量化（I/O、系统调用、跨层调用、缓存/数据移动 vs 单条乘法），不凭直觉先重写语言或替换乘法。

### B3. 后续复习入口

- 首次间隔复习：原排程 2026-12-22，实际 2026-12-23 开始、2026-12-26 完成；Q1–Q3 独立正确，Q4 缓冲/刷新反复、Q5 首答误判后短复测正确（详见 `profile/REVIEW_QUEUE.md` 历史与 `state/SESSION_LOG.md` S-002）。
- 短间隔复测（2026-12-27，实际完成）：Q1 输出缓冲/刷新（含 `SIGKILL`、`fflush`/`fsync`）与追问正确；Q2 验证流程观察时机正确但重编译确认偏用 `nm`/`otool`（仍 `ERR-006` `REVIEW`）；Q3 `.o`/链接/`dyld` 失败与 Q4 机制抽查正确；`ERR-002`/`ERR-007` 转 `RESOLVED`，`ERR-005` 转 `REVIEW`（1/2 连续正确）；维持 L2（详见 [ASSESSMENT.md](ASSESSMENT.md) 第 8 节与 `state/SESSION_LOG.md` S-003）。
- 下次间隔复习：**2026-12-30**（+3 天，P1；重点 `ERR-005` 第二次连续独立正确、`ERR-006` 直接确认重编译/运行路径、`WK-005` 证据清单/性能数量级；详见 `profile/WEAKNESSES.md`、`MISTAKES.md`、`REVIEW_QUEUE.md`）。
- 学习者 C4 深层疑问（见 A4）留待 M01 后续/M02/M03/M06/M14 等相关课程逐步查证，不在 Day 001 一次展开。

---

## C. AI 补充内容（预习/术语卡，不计入掌握证据）

> 本节由导师预先准备，仅供查阅与后续间隔复习；掌握等级只依据学习者真实解释、实验与考核证据。

### C1. 今日 4 个技术英语术语卡

| # | English | 中文 | 中文解释（技术含义） | 常见使用场景 | 官方/典型表达示例 | 我的记忆提示（学习者可补充） |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **ISA (Instruction Set Architecture)** | 指令集架构 | 软件与处理器之间的契约，规定指令、寄存器、数据类型、寻址、特权与异常等软件可见规则；如 AArch64、x86-64、RISC-V | 编译器后端目标选择、架构文档、性能优化、跨平台发布 | “targeting the AArch64 instruction set architecture” | 待学习者补充 |
| 2 | **Symbol / Undefined Symbol** | 符号 / 未定义符号 | 符号是目标文件中表示函数/全局变量等名字的条目；未定义符号是当前目标文件引用但尚未在此定义、需在链接时解析的符号 | 编译/链接报错、`nm` 检查、库接口排查 | “`_printf` is an undefined external symbol” | 待学习者补充 |
| 3 | **Relocation** | 重定位 | 链接/加载时根据最终地址修正指令或数据中地址引用的信息与机制 | 目标文件格式、链接器实现、二进制分析 | “relocation entries that the linker applies” | 待学习者补充 |
| 4 | **System Call** | 系统调用 | 用户态程序请求内核提供受保护服务（文件、内存、进程、设备等）的受控接口 | 操作系统接口、性能分析（strace/dtruss）、库函数实现、安全边界 | “the C library issues a system call to write to a file descriptor” | 待学习者补充 |

> 提示：这四个术语在学习后的复习中会以主动回忆方式检查（“不看资料用自己的话解释，并举一个你在本机可观察到的例子”），不是只考英文拼写。

### C2. 最小背景补充：几个容易查证的平台事实

- 本机为 **Apple Silicon（arm64 / AArch64）**、macOS；这里的实验工具链是 **Apple clang**，可执行文件格式为 **Mach-O**。这些是**当前平台相关事实**，不是所有计算机的普遍规律。
- `clang` 命令在本课程中同时充当**编译器驱动（driver）**：它会协调预处理、编译、汇编、链接等步骤；`-S` 与 `-c` 让流程分别停在汇编文本与目标文件阶段。具体选项含义可在本机 `man clang` 或官方 Clang Command Guide 查证。
- `nm` 用于查看符号表，`file` 用于识别文件类型，`otool -L` 用于查看 Mach-O 动态库依赖；它们的显示格式和可用选项随平台/版本而异，Linux 上对应工具有所不同。
- C 函数名在 macOS 目标文件里常带下划线前缀（如 `_square`、`_main`），这是平台符号命名约定（ABI/目标格式层面），不是 C 语言要求；不同平台可能不同。
- `#include <stdio.h>` 由预处理器处理，它引入 `printf` 等声明；`printf` 的**实现**在系统 C 库中，运行时通过动态链接机制关联。`printf` 是用户态运行库函数，最终通过系统调用写出字节；缓冲策略（行缓冲/全缓冲/退出刷新）会影响你“何时看到输出”。
- 本机初始化环境验证信息（供理解，不是你的实验输出）：macOS 26.5.2（25F84）arm64、Apple clang 21.0.0、Xcode CLT 可用。完整预检记录在 [LAB.md](LAB.md) 第 6 节。

### C3. 与知识库的关联

- 知识点文件：[CS-ARCH-001 计算机系统全景](../../../knowledge/computer-architecture/CS-ARCH-001-computer-system-overview.md)（2026-12-27 更新：`status: review`、`mastery: L2`、`lastReviewed: 2026-12-27`、`nextReview: 2026-12-30`；首次巩固期，不是永久掌握）。
- 本文件 A 区真实记录、LAB 真实输出与 ASSESSMENT 真实回答已用于更新知识文件证据表、[技能矩阵](../../../profile/SKILL_MATRIX.md)、[薄弱点](../../../profile/WEAKNESSES.md)、[错题](../../../profile/MISTAKES.md)、[复习队列](../../../profile/REVIEW_QUEUE.md)、[进度](../../../profile/PROGRESS.md)、[会话日志](../../../state/SESSION_LOG.md) 与当日 [SUMMARY.md](SUMMARY.md)。后续复习结果将继续追加，不预填未来日期或虚假掌握。
