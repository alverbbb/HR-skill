# 输入、交接与编排

## 现有契约与触发

本项目 jd-builder 默认输出岗位概况、岗位职责、能力与任职要求、招聘优先级表（要求/分类/依据及来源/状态）、招聘关键词、待确认事项；它没有 JSON、job_id、版本字段或调用其他技能的指令。talent-mapping 可直接解析该文本；不存在字段写 null、未知列表写 []，不得自动补造。独立调用可直接传原始 JD；编排调用用下方共同信封。只有用户明确要求 JD 后 mapping，或任务中明确包含两步时，才继续第二步；单独生成 JD 不应自行追加行业研究。

## 机器可读信封 v1

JSON 是约定而非已实现的 API/schema 验证器。字符串缺失用 null，列表未知用 []，不能用空列表表示已确认不存在。`source` 可为原文摘录或文件及位置；用户输入与公开证据分开，状态可为 confirmed、proposed、unknown、conflict。版本由用户提供；没有版本则 null；不得虚构 ID 或版本。岗位版本改变时重新生成画像并标记先前图谱需要复核。

```json
{
  "schema_version": "1.0",
  "job_id": null,
  "jd_version": null,
  "job": {"title": null, "business_direction": null, "location": null, "level": null, "objective": null},
  "responsibilities": [{"text": "", "source": "", "status": "confirmed"}],
  "core_requirements": [{"text": "", "category": "must", "source": "", "status": "confirmed"}],
  "keywords": {"original": [], "search_expansions": []},
  "constraints": {"industries": [], "geographies": [], "excluded_companies": [], "mode": "quick"},
  "open_questions": [],
  "mapping": {
    "as_of": null, "industry_map": [],
    "companies": [{"name": "", "tier": "T1", "business_line": null, "location": null, "related_roles": [], "capability_mapping": [], "rationale_inference": "", "evidence": [{"claim": "", "url": "", "page_date": null, "verified_at": ""}], "confidence": "low", "gaps": [], "next_actions": [], "shortlist": false}],
    "search_queries": [], "supply_evidence": [], "limitations": []
  }
}
```

`category` 为 must、plus、trainable、unconfirmed；`tier` 为 T1/T2/T3；`mode` 为 quick/deep；可信度为 high/medium/low。证据日期格式 YYYY-MM-DD，仅在实际访问核验后填写；无公开证据不创建事实 claim。JD 阶段 mapping 可为 null，mapping 阶段保留原输入并填充。空字符串仅为示意，实际缺失用 null 或省略元素。

## 可选 jd-builder 追加片段（未修改现有文件）

```markdown
当用户明确要求岗位画像后继续行业人才地图时，在完成默认输出后，按 talent-mapping/references/handoff.md 的 v1 信封附 JSON；保留证据与待确认状态，未提供的 ID 和版本填 null。随后若当前运行环境可访问 talent-mapping，则读取该技能并将同一 JSON 和完整 JD 输出交给它；否则输出交接材料并提示用户在可用环境中运行。不得宣称已自动调用。
```

## 可复制的提示词编排示例

```text
请先使用 jd-builder 整理下面的 JD，并保留各要求的依据与确认状态；然后使用 talent-mapping 做快速版行业人才地图。先将 JD 输出转换为 talent-mapping/references/handoff.md 的 v1 JSON，未知 job_id 和版本填 null；在同一会话把该 JSON 和完整 JD 结果传给下一步，不要要求我再次输入。请实时查证公开市场信息；无法联网时明确说明并交付假设及待核实计划。
【在此粘贴 JD】
```

## 可选招聘 workflow orchestrator 示例

这是提示词示例，不是已部署服务或自动触发器。环境必须能发现并读取两个技能，且模型能保留上下文；跨会话或程序自动串联还需宿主实现持久存储、技能调用/任务调度、错误处理和网络访问。技能被自动选中取决于宿主配置及模型判断，frontmatter 本身不能保证触发或调用。

```text
你是招聘工作流编排者。用户请求 JD 和人才地图时：
1. 读取并执行 jd-builder，生成完整画像；按 v1 交接协议转换，缺失值为 null，不推测 ID 或版本。
2. 在当前上下文保留完整画像及 JSON；读取并执行 talent-mapping，将两者作为输入，运行用户指定模式（默认 quick）。
3. 若第二个技能或实时搜索不可用，停止宣称已完成该部分，返回 JD、JSON、失败原因及可复制的下一步；不得伪造结果。
4. 交付完整画像、地图与更新后的 JSON；除非明确另行授权，不执行个人筛选或发送消息。
```
