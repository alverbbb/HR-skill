# 交接与编排

兼容 talent-mapping/references/handoff.md 的 v1 信封：保留 schema_version、job_id、jd_version、job、responsibilities、core_requirements、mapping 及其来源与状态；将以下 offer_strategy 作为可选扩展。此扩展是约定，不是已部署 API 或验证器。原始文本也可输入；不能假设上游输出天然含字段。未知标 null；数组 [] 表示未提供或未提取，不能解释为已确认不存在；缺失 ID/版本不编造。金额注明币种、税前/税后、期间、保证性、来源、日期、状态及条件；冲突分别保留。最小必要传递，避免不必要敏感个人信息。

```json
{
  "schema_version": "1.0", "job_id": null, "jd_version": null,
  "job": {"title": null, "location": null, "level": null},
  "offer_strategy": {
    "as_of": null, "jurisdiction": "中国大陆", "currency": "CNY", "tax_basis": "税前",
    "job_value_evidence": [], "interview_evidence": [], "market_evidence": [],
    "compensation_items": [], "candidate_expectations": [], "explicitly_acceptable_conditions": [],
    "initial_budget": null, "approved_limits": [], "plans": [],
    "intent_status": null, "intent_evidence": [], "open_questions": [],
    "approvals": [], "next_actions": [], "disclosure_scope": null
  }
}
```

`compensation_items` 每项包含 subject（current_contract/current_actual/current_target/proposed）、component、amount、period、guarantee_status、payment_conditions、source、date、verification_status；无法表达确定金额用 null 和 open_questions，实际、目标与保证不可混同。`market_evidence` 含 claim、url、region、role_level、page_date、verified_at、sample、cash_basis、limitations；不存在证据不造 claim。`interview_evidence` 含岗位能力、证据来源、类型、时间、验证状态和限制；不造面试结论。`plans` 含名称、项目、稳定年度/首年口径与金额、预算对照、审批状态；`approvals` 含条款、审批人、状态、日期与权限范围；`next_actions` 含动作、负责人、时间及联系许可。保留原始原话、来源及冲突，不将无记录翻译成拒绝或同意。

直接调用示例：

```text
使用 offer-strategy 的 quick 模式，分析以下候选人的当前薪酬与拟议方案，标出保证和目标口径及关键缺口：【粘贴材料】
使用 offer-strategy 的 negotiation 模式，依据以下已批准范围及候选人原话，准备沟通计划和微信话术：【粘贴材料】
使用 offer-strategy 的 follow-up 模式，仅生成接受后的入职前跟进记录及清单：【粘贴材料】
先使用 jd-builder、talent-mapping 整理岗位和可核验市场材料，再将结果、实际面试证据和下列薪酬资料交给 offer-strategy 做 standard 方案；保留来源、未知和人工审批节点：【粘贴材料】
```

以上是提示词，不是自动编排。只有用户请求多步、当前环境能发现并读取相关技能且保留上下文时才在会话中依次执行；技能不可用时输出交接和缺口，不宣称调用。跨会话自动化还需宿主实现技能发现和调用、状态持久化、权限/审批、调度、失败处理与必要的联网；frontmatter 不保证触发。
