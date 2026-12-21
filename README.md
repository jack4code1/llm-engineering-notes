# 大模型工程学习笔记

从模型配置估算资源需求，再通过论文消融和推理系统分析验证判断。[学习交接](progress/current.md) · [首课：参数口径](notes/qwen4-memory.md)

## 本体与领域模型专题

**[五模块精华与自测](notes/ontology-review.md)** · [30 张 Mermaid 图](notes/ontology-atlas.md) · [六个回放用例](code/replay_allocation.py)

GPU 在 10:02 告警，10:05 换给另一个作业。10:08 开始排查时，怎样找到当时的作业？从这个问题出发，串起业务建模、工具调用、检索、训练与验收。

## 阅读笔记

1. [Qwen4 架构与推理要点](papers/qwen4.md) · MoE、PLE、GDN、QSA、门控残差与投机解码
2. [本体与知识图谱](notes/ontology.md) · 从节点告警回溯作业分配，区分逻辑推理与故障归因
3. [Palantir Foundry 与 AIP](notes/palantir-aip.md) · 对象查询、函数与受控操作
4. [RAG、GraphRAG 与本体查询](notes/graphrag.md) · 故障证据、检索路径与选型评测
5. [算力本体平台设计](notes/compute-ontology.md) · GPU 告警回溯、分配历史与操作验收
6. [领域模型研发路线](notes/domain-model.md) · 继续预训练、监督微调、LoRA、偏好优化与部署验收

## 第一阶段路线

2026-12-21 核查。博客按发布日期标识，网页内容可能更新。

|资料|精读顺序|略读|
|---|---|---|
|[Hugging Face · Qwen 4](https://huggingface.co/blog/qwen4) · 2026-12-04|参数口径 → MoE 路由 → 逐层 N-gram 嵌入 → 混合注意力与缓存 → 门控残差 → 多词元预测|榜单、云部署、强化学习示例|
|[Qwen3.8-Next 论文](https://arxiv.org/abs/2608.30320v1) · v1，2026-08-31|对照标准 Transformer 推导 Gated DeltaNet 和 Qwen Sparse Attention，读消融、训练稳定性与计算预算，逐项对照 Qwen4|逐项榜单及重复实验设置|
|[vLLM 分离式推理](https://vllm-project.github.io/2026/09/29/disaggregated-serving-guide.html) · 2026-09-29，示例要求 v0.31.0 起|预填充与解码争用 → KV 缓存传输成本 → CPU 工作拆分，延伸比较张量、流水线和专家并行|启动命令与集群配置|

阶段自测目标是解释给定模型能否装下、每步访问什么，以及什么流量下拆分服务值得付出通信成本。
