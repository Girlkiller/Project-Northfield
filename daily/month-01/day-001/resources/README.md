# 学习资源（Day 001）

本目录用于保存原创图解、实验数据与合法参考资料索引。本学习日**只提供链接与索引，不复制受版权保护的整书或付费内容**。外部链接在初始化时经过 HTTP 可访问性检查（2026-12-15）；若日后失效，请在官方站点检索最新入口并在笔记中记录查阅日期。

## 1. 今日关联资料（合法入口）

| 资料 | 作者 / 机构 | 入口 | 阅读建议与适用范围 |
| --- | --- | --- | --- |
| *Computer Systems: A Programmer's Perspective*（CS:APP, 3rd ed.）第 1 章 “A Tour of Computer Systems” | Randal E. Bryant, David R. O'Hallaron / CMU | <https://csapp.cs.cmu.edu/> | 课程主线参考：第 1 章从 `hello.c` 讲到编译、存储层次、OS 与网络；**只读你合法持有的版本，不复制正文到仓库**。可先读中文/英文任选版本，重点对照生命周期图 |
| Nand2Tetris | Shimon Schocken, Noam Nisan | <https://www.nand2tetris.org/> | 后续数字逻辑与 CPU 构造的补充课程；今天可看课程介绍，建立“从门到计算机”的直觉，不必提前做项目 |
| CS61C（Computer Architecture） | UC Berkeley | <https://cs61c.org/> | 后续数据表示、RISC-V、流水线、Cache 的公开课程补充；今天不要求系统学习 |
| Clang Command Guide | LLVM Project | <https://clang.llvm.org/docs/CommandGuide/clang.html> | 查证 LAB 中 `-S`、`-c`、`-O0`、`-g`、`-std=c17`、`-arch` 等选项含义的官方说明 |
| *Operating Systems: Three Easy Pieces*（OSTEP） | Remzi H. Arpaci-Dusseau, Andrea C. Arpaci-Dusseau / UW–Madison | <https://pages.cs.wisc.edu/~remzi/OSTEP/> | 今天只需知道“操作系统负责虚拟化、并发、持久化”的全景；M02 开始系统学习 |
| RFC Editor（HTTP/TCP/IP 等标准入口） | IETF / RFC Editor | <https://www.rfc-editor.org/> | M03 网络阶段才深入；今天不用读 RFC |
| 本机系统手册 | Apple / 本机系统 | 终端运行 `man clang`、`man ld`、`man nm`、`man otool`、`man file` | 查证工具行为与平台细节；注意手册版本随 macOS/Xcode 变化。若 `man` 分页不方便，可用 `man clang \| col -b \| head -80` 查看纯文本（取决于本机 `col` 可用性） |

> 注：本机预检为 macOS 26.5.2 arm64、Apple clang 21.0.0。其他平台（Linux ELF、Windows PE、x86）工具与输出会不同；请以当前环境实际输出为准并在笔记中注明环境。

## 2. 外部资料记录规范

之后引用资料时请记录：标题、作者/机构、链接、版本或 Commit、查阅日期、适用范围、相关知识。**不确定是否读过/可访问的资料不写进“参考资料”**；若资料失效，标注“失效/待重新检索”，不要编造替代链接。

## 3. 资料使用边界

- 不下载或提交未经授权的完整书籍、付费课程、带版权保护的长篇摘录；本仓库只保留合法链接、必要短引用与自己的理解笔记。
- 外部资料可能更新或与课程表述有出入：以官方文档/标准/源码为准；发现不一致时记录版本与证据并反馈导师。
- 本日**无需**提前购买任何书籍；先用免费合法资料与课堂材料完成 Day 001。

[返回 Day 001 学习导航](../README.md) ｜ [查看课程大纲中的阅读清单](../../../../curriculum/READING_LIST.md)
