# 安全（security）

> 领域前缀：`SEC` ｜ 上级索引：[knowledge/INDEX.md](../INDEX.md) ｜ 课程大纲：[curriculum/SYLLABUS.md](../../curriculum/SYLLABUS.md)

## 定位

把安全作为所有系统的横切属性：在边界处验证输入、最小化权限、保护凭据与数据，并理解常见攻击面与防御权衡。

## 核心范围

- 内存安全、未定义行为、整数溢出与缓冲区边界
- 输入验证、认证、授权、会话与最小权限
- 密码学应用基础：哈希、对称/非对称加密、签名、随机数（正确使用而非造轮子）
- Web/API 安全：注入、XSS、CSRF、SSRF、越权等基础
- AI 安全：Prompt Injection 防护、工具权限隔离、沙箱、数据外泄边界

## 编号示例（命名约定）

- `SEC-MEM-001 内存安全与边界`
- `SEC-AUTH-001 认证与授权`
- `SEC-CRYPTO-001 密码学应用基础`
- `SEC-AI-001 提示注入与 Agent 权限隔离`

## 当前状态

- 当前暂无已建立的知识点文件；相关知识点（如 `SEC-MEM-001` 等编号示例仅表示命名约定，不代表已建文件）会在对应学习日准备时按模板创建，不预建空壳。

## 维护规则

- 新知识点在对应学习日正式准备时按 [KNOWLEDGE_POINT.md](../../templates/KNOWLEDGE_POINT.md) 建立，`mastery` 初始为 `L0`。
- 只有真实回答、实验、代码、变式或复习证据才能改变掌握等级与复习日期；等级同步到 [技能矩阵](../../profile/SKILL_MATRIX.md) 与 [复习队列](../../profile/REVIEW_QUEUE.md)。
- 全局依赖、前置知识与后续用途以 [KNOWLEDGE_GRAPH.md](../../curriculum/KNOWLEDGE_GRAPH.md) 为准；本页只说明领域范围与入口。
