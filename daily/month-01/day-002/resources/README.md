# 学习资源（Day 002）

本目录用于保存原创图解、实验数据与合法参考资料索引。本学习日**只提供链接与索引，不复制受版权保护的整书或付费内容**。

## 1. 今日关联资料（合法入口）

| 资料 | 作者 / 机构 | 入口 | 阅读建议与适用范围 |
| --- | --- | --- | --- |
| ISO/IEC 9899:2011（C11）公开草案 N1570 | ISO/IEC JTC1/SC22/WG14 | <https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf> | 查证 C 标准中的对象表示、`sizeof`、整数类型、位与字节相关措辞（如 6.2.6、6.5.3.4、7.20）；草案与正式标准可能有差异，课程以本机实现实际行为为观察对象 |
| cppreference：C `sizeof` 运算符 | cppreference.com 社区 | <https://en.cppreference.com/w/c/language/sizeof.html> | 查阅 `sizeof` 的返回类型、对类型/表达式的用法与限制 |
| cppreference：C 整数转换与 `printf` 格式 | cppreference.com 社区 | <https://en.cppreference.com/w/c/io/fprintf.html> | 查阅 `%x`/`%X`、宽度、精度与参数类型要求；注意格式说明符与实参类型不匹配是未定义行为 |
| Python 官方文档：内置函数 `bin()`、`hex()`、`int()` | Python Software Foundation | <https://docs.python.org/3/library/functions.html> | 可用作手工转换的独立交叉验证工具（可选），理解 Python 整数是任意精度、与 C 固定宽度类型不同 |
| *Computer Systems: A Programmer's Perspective*（CS:APP, 3rd ed.）第 2 章 “Representing and Manipulating Information” | Randal E. Bryant, David R. O'Hallaron / Pearson | 出版社官方站：<https://csapp.cs.cmu.edu/> | 系统的数据表示参考；可对照十六进制表示与位模式，**只读你合法持有的版本，不复制正文到仓库**；Day 002 只取进制表示与位/字节基础，补码与浮点留到 Day 003/005 |
| 本机系统手册 | Apple / 本机系统 | 终端运行 `man clang`、`man printf` | 查看编译选项与 `printf` 格式说明；手册随 macOS/Xcode 版本变化，以实际为准 |

## 2. 外部资料记录规范

之后引用资料时请记录：标题、作者/机构、链接、版本或查阅日期、适用范围、相关知识。**不确定是否读过/可访问的资料不写进“参考资料”**；若资料失效，标注“失效/待重新检索”，不要编造替代链接。

## 3. 资料使用边界

- 不下载或提交未经授权的完整书籍、付费课程、带版权保护的长篇摘录；本仓库只保留合法链接、必要短引用与自己的理解笔记。
- 外部资料可能更新或与课程表述有出入：以官方文档/标准/源码为准；发现不一致时记录版本与证据并反馈导师。
- 本日**无需**提前购买任何书籍；先用免费合法资料与课堂材料完成 Day 002。

[返回 Day 002 学习导航](../README.md) ｜ [查看课程大纲中的阅读清单](../../../../curriculum/READING_LIST.md)
