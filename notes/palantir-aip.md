# Palantir Foundry 与 AIP 中的本体和工具调用

2026-12-21 · 官方文档导读与假设案例，未在产品中实测。

Foundry 提供数据集成和应用开发能力。Ontology 把数据、逻辑、操作和安全控制组织在业务对象周围。AIP 将模型接入这些业务能力。下面按职责拆解，实际产品共享多项服务。

## 从业务问题选择工具

| 需求 | 能力 | 需要验证的边界 |
|---|---|---|
| 哪些任务在告警节点上运行 | 对象查询，沿关联查找任务 | 查询范围、数据更新时间、当前与历史分配 |
| 候选节点能否接收任务 | 函数封装调度判断 | 型号、显存、配额、检查点、资源是否已预留 |
| 同类故障以往怎么处理 | 语义检索历史工单 | 历史建议是否适用于当前硬件与版本 |
| 创建工单 | Action 写入工单对象 | 提交条件、实际写入结果、外部同步状态 |

模型可依据工具说明选择调用并构造参数。只提供任务需要的对象类型和字段可以减少上下文开销。工具的可见范围与业务系统的授权检查都需要配置。

## 示例：只允许建单的运维助手

```mermaid
flowchart TD
    U[用户提出排查请求] --> Q[按用户权限查询节点与任务]
    Q --> F[调用调度检查函数]
    F --> D[展示证据、建议与工单草稿]
    D --> C{确认当前草稿}
    C -->|否| X[结束，未写入]
    C -->|是| P{重新检查权限和提交条件}
    P -->|不满足| R[说明原因，必要时刷新草稿]
    P -->|满足| A[提交创建工单操作]
    A --> V[核对返回结果与工单编号]
```

示例只向助手提供创建工单的写操作。确认草稿表达用户意愿，提交条件决定操作能否执行。创建工单不会自动迁移任务。若还需同步外部系统，分别记录本地创建与外部受理结果。

回归测试：已有相同告警工单时提示复用。确认前权限被撤销时拒绝提交。写入超时时先按请求标识核对结果，避免重复建单。以上均为案例设计。

## 官方依据

- [AIP 架构](https://www.palantir.com/docs/foundry/architecture-center/aip-architecture) 与 [Ontology](https://www.palantir.com/docs/foundry/ontology)
- [Chatbot Studio 工具](https://www.palantir.com/docs/foundry/chatbot-studio/tools) 与 [Agent Builder 核心概念](https://www.palantir.com/docs/foundry/agent-builder/core-concepts)
- [Action 权限与提交条件](https://www.palantir.com/docs/foundry/action-types/permissions)
