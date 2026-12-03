# HR-skill

## hr-workflow：HR 总控与跨会话续接

招聘主线涵盖 JD、人才地图、触达、筛选、面试、Offer 和入职前跟进。hr-talking 贯穿候选人沟通；employee-exit 独立处理。总控只选当前步骤并交接材料，不发送消息或做用人决定。

- [总控 Skill](hr-workflow/SKILL.md) · [跨会话用法](hr-workflow/references/cross-chat.md) · [岗位档案模板](hr-workflow/templates/job-card.md) · [验证样例](hr-workflow/examples/acceptance.md)
- 已有适用的专项 Skill 不需要重装；当前环境需要能读取要运行的 Skill。安装总控时，在 Codex 中指定当前分支的 `hr-workflow/` 目录。岗位档案和候选人材料保存在用户授权的工作位置，不放进此代码仓库。

## jd-builder：招聘需求与 JD 整理

将 JD 原文或零散用人需求整理为岗位职责、能力要求、招聘关键词，以及必须项、加分项和可培养项。技能会标注信息缺口和待确认事项，适合 HRBP 招聘沟通。

## talent-mapping：行业人才地图

基于岗位画像和实时公开资料分析人才来源、目标公司分层及寻访方向；可衔接 jd-builder。详见 [talent-mapping/SKILL.md](talent-mapping/SKILL.md)。

## resume-tagger：简历事实提取

从简历中整理工作年限、工作履历、项目经历、技能证据和信息缺口，保留原文依据及未验证状态，不进行岗位匹配或筛选。技能内容可在 [resume-tagger/SKILL.md](resume-tagger/SKILL.md) 查看和编辑。

## resume-screener：岗位匹配与人才评估

对照岗位要求和简历、面试等材料整理岗位相关证据、信息缺口及核实问题，辅助人工评估，不自动作招聘决定。查看 [resume-screener/SKILL.md](resume-screener/SKILL.md)。

## offer-strategy：Offer 策略与意向管理

支持薪酬分析、Offer 方案与谈判准备、审批及入职前跟进；供人工决策与沟通。详见 [offer-strategy/SKILL.md](offer-strategy/SKILL.md)。

## hr-talking：候选人沟通话术

根据岗位、候选人已知事实和沟通节点，生成适合微信、BOSS 直聘、邮件或电话的中文话术初稿。仅起草，不发送，不编造信息或作招聘决策。技能内容可在 [hr-talking/SKILL.md](hr-talking/SKILL.md) 查看和编辑。

## interview-builder：结构化面试准备

根据岗位要求和候选人材料生成面试提纲、追问、岗位相关评价锚点和记录表；默认 45 分钟 HR 初面，不预设评分或作录用决定。可在 [interview-builder/SKILL.md](interview-builder/SKILL.md) 查看和编辑。

## employee-exit：员工离职与劳动关系退出

支持离职访谈、协商解除、合规路径核查、补偿测算及交接准备。默认中国大陆，具体规则须按所在地和处理日期核验，并由法务复核。可查看和编辑 [employee-exit/SKILL.md](employee-exit/SKILL.md)。

## 在 Codex 中安装

在自己的 Codex 对话中发送：

> 请从 https://github.com/alverbbb/HR-skill/tree/main/jd-builder 安装 jd-builder 技能。

安装 talent-mapping 时，在 Codex 对话中发送：

> 请从 https://github.com/alverbbb/HR-skill/tree/main/talent-mapping 安装 talent-mapping 技能。

安装 resume-tagger 时，在 Codex 对话中发送：

> 请从 https://github.com/alverbbb/HR-skill/tree/main/resume-tagger 安装 resume-tagger 技能。

安装 resume-screener 时，在 Codex 对话中发送：

> 请从 https://github.com/alverbbb/HR-skill/tree/main/resume-screener 安装 resume-screener 技能。

安装 offer-strategy 时，在 Codex 对话中发送：

> 请从 https://github.com/alverbbb/HR-skill/tree/main/offer-strategy 安装 offer-strategy 技能。

安装 hr-talking 时，在 Codex 对话中发送：

> 请从 https://github.com/alverbbb/HR-skill/tree/main/hr-talking 安装 hr-talking 技能。

安装 interview-builder 时，在 Codex 对话中发送：

> 请从 https://github.com/alverbbb/HR-skill/tree/main/interview-builder 安装 interview-builder 技能。

安装 employee-exit 时，在 Codex 对话中发送：

> 请从 https://github.com/alverbbb/HR-skill/tree/main/employee-exit 安装 employee-exit 技能。

安装后，在下一轮对话中即可使用。例如：

> 使用 jd-builder 整理以下招聘需求，列出岗位职责、能力要求、关键词、必须项、加分项和可培养项；缺失信息请标注待确认。  
> （在此粘贴招聘需求）

使用 talent-mapping 的示例：

> 请先使用 jd-builder 整理以下 JD，然后使用 talent-mapping 根据结果做快速版人才地图，核验公开来源并标注待确认信息。（在此粘贴 JD）

技能衔接依赖当前环境能够发现技能并保留上下文，提示词不保证自动调度；无法实时检索时应标明限制。详细交接方案见 [交接协议](talent-mapping/references/handoff.md)。

使用 resume-tagger 的示例：

> 使用 resume-tagger 整理以下简历，提取工作年限、项目经历、技能证据和信息缺口，并标明原文依据。请勿进行岗位匹配或筛选。

使用 resume-screener 的示例：

> 使用 resume-screener 对照以下岗位要求和候选人材料，列出相关证据、信息缺口与待核实问题，供人工评估。

使用 offer-strategy 的示例：

> 使用 offer-strategy 分析以下候选人的薪酬与 Offer 方案，区分保证、目标和实际收入，标明审批状态与待确认事项。

使用 hr-talking 的示例：

> 使用 hr-talking，根据以下岗位信息和沟通节点，起草一条简洁自然的微信邀约话术；缺失信息请标注待确认。

使用 interview-builder 的示例：

> 使用 interview-builder，根据以下岗位要求和候选人简历，准备 45 分钟 HR 初面提纲，包括统一核心题、个性化核实题、追问和空白面试记录表。

使用 employee-exit 的示例：

> 使用 employee-exit，帮我梳理以下离职场景的事实、待核实事项、沟通准备和补偿测算；请核查适用地最新官方规则。

## 下载

也可以[下载整个仓库的 ZIP](https://github.com/alverbbb/HR-skill/archive/refs/heads/main.zip)，解压后可分别找到 `jd-builder/SKILL.md`、`resume-tagger/SKILL.md` 和 `resume-screener/SKILL.md`。也可单独下载 [offer-strategy 技能包](offer-strategy.zip)、[talent-mapping 技能包](talent-mapping.zip)、[hr-talking 技能包](hr-talking.zip)、[interview-builder 技能包](interview-builder.zip)或 [employee-exit 技能包](employee-exit.zip)。ZIP 便于保存和分享，但下载并解压本身不会自动安装技能；在 Codex 中使用上述安装提示即可。

技能内容可在 [jd-builder/SKILL.md](jd-builder/SKILL.md) 查看和编辑。
