<p align="center">
  <img src="./assets/readme-cover-zh.webp" alt="Career OS：红丝带串起的文件阶梯" width="100%">
</p>

<p align="center">
  <h1 align="center">Career OS</h1>
  <p align="center">面向高标准职业发展的证据优先 Agent Skills 系统。</p>
  <p align="center">
    <a href="README.md">English</a> ·
    <a href="#快速开始">快速开始</a> ·
    <a href="docs/architecture.md">架构</a> ·
    <a href="docs/evaluation.md">评测</a>
  </p>
</p>

[![CI](https://github.com/MavCui/Career-OS/actions/workflows/ci.yml/badge.svg)](https://github.com/MavCui/Career-OS/actions/workflows/ci.yml)

Career OS 是一套跨 Agent Runtime、以 Markdown 为核心的职业准备 Skill 系统。它将零散的履历、项目材料、JD 和面试反馈组织为一套可追溯、可复用、可防守的职业资产，用于建立 Career Profile、深挖项目、构建 Story Bank、生成定向简历，以及进行面试训练、模拟、速答和复盘。

它服务于严肃的职业准备，而不是漂亮但脆弱的表述。每一条正式 Claim 都要回到证据与确认状态；每一份产物都共享同一套事实边界。

## 为什么是 Career OS

许多职业准备工具只处理一份简历或一轮面试。Career OS 管理的是职业叙事的完整生命周期：从原始项目材料出发，发现可深挖的信号，确认事实与边界，再把同一组可信内容稳定地带入 Story Bank、简历和面试表达。

系统不预设国家、语言、公司文化或岗位权重。具体机会的 Target Model 始终由用户提供的实际 JD、公司与产品信息，以及当前公开研究动态构成。

## 两种使用方式

| 方式 | 适用场景 | 结果 |
|---|---|---|
| 统一入口 | 需求还不清晰，或希望系统主动推进 | `career-os-router` 根据当前状态选择最少必要 Skill，并只停在关键确认点。 |
| 独立 Skill | 已明确需要做项目深挖、模拟面试或复盘 | 直接调用对应 Skill，并共享 Candidate Career State。 |

## 系统如何保持可信

Career OS 使用共享的 Candidate Career State，记录证据、Claim、经历、项目、故事、目标机会、面试记录与缺口。每个 Claim 都有状态，例如 `source-supported`、`user-confirmed`、`candidate` 和 `bounded`。

正式简历和面试表达只能使用已确认事实，或带清晰限定条件的内容。行业推演用于提出更深的问题和准备方向，不能被当作候选人的既有经历。这个边界让系统能够默认升维，同时不把补全变成虚构。

## 工作流

```text
Career Profile
-> Project Deep Dive
-> Story Bank
-> JD and Company Research
-> Targeted Resume
-> Interview Preparation
-> Practice or Mock
-> Live Interview
-> Debrief and Write-back
```

总路由可以自动串联工作，但只会在三个地方请求确认：Deep-Dive Map 范围、高风险 Claim，以及正式产物发布。

## Skill 地图

| 层级 | Skill | 负责内容 |
|---|---|---|
| 统一入口 | [`career-os-router`](skills/career-os-router/SKILL.md) | 识别用户状态，调用最小必要的 Skill 组合，并推进到确认点。 |
| 事实底座 | [`career-state-protocol`](skills/career-state-protocol/SKILL.md) | 管理证据、Claim、冲突、事实晋升和跨 Skill 一致性。 |
| 职业资产 | [`career-profile-builder`](skills/career-profile-builder/SKILL.md) | 建立稳定档案、能力矩阵、职业定位、表达边界和缺口。 |
| 职业资产 | [`project-deep-dive`](skills/project-deep-dive/SKILL.md) | 生成 Deep-Dive Map，将项目提升到可防守的产品和技术深度。 |
| 职业资产 | [`story-bank-builder`](skills/story-bank-builder/SKILL.md) | 按能力覆盖、证据强度和追问安全性构建 Story Bank。 |
| 目标机会 | [`jd-company-research`](skills/jd-company-research/SKILL.md) | 研究具体 JD、公司与产品，构建动态 Target Model。 |
| 目标机会 | [`resume-builder`](skills/resume-builder/SKILL.md) | 生成通用或定向简历内容，执行 Claim 与 ATS 内容审计。 |
| 面试执行 | [`interview-prep`](skills/interview-prep/SKILL.md) | 生成分轮次问题地图、故事映射和训练计划。 |
| 面试执行 | [`answer-coach`](skills/answer-coach/SKILL.md) | 优化单题口语表达、时长梯度和追问防守。 |
| 面试执行 | [`mock-interview`](skills/mock-interview/SKILL.md) | 运行带反馈训练或不中断的正式模拟面试。 |
| 面试执行 | [`live-interview`](skills/live-interview/SKILL.md) | 在真实面试中优先返回能立刻说出的短答案。 |
| 面试执行 | [`interview-debrief`](skills/interview-debrief/SKILL.md) | 先捕获现场记忆，再复盘表现并回写长期状态。 |

## 快速开始

将所需目录安装到 Agent Runtime 的 Skill 目录。每次使用专业 Skill 时都应同时安装 `career-state-protocol`；需要统一入口时，安装全部 Skill 和 `career-os-router`。

```bash
git clone https://github.com/MavCui/Career-OS.git
cp -R Career-OS/skills/* ~/.codex/skills/
```

核心系统不依赖 Notion、特定文档格式或单一模型供应商。其他 Agent Runtime 使用其各自的 Skill 目录即可。

## 常见入口

```text
帮我建立 Career Profile，主动发现需要补齐的能力与证据。

这是我的项目材料。先给 Deep-Dive Map，再逐项追问我。

这是 JD、公司和简历。研究岗位后生成分轮次面试准备包。

正式模拟面试，五题，中途不要反馈。

我正在面试，帮我用 30 秒回答这个问题。
```

## 评测与发布质量

```bash
python3 -m unittest discover -s tests -v
```

仓库包含匿名 Fixtures、压力场景、硬失败规则与人工评分 Rubric。静态测试覆盖结构、引用、路由和关键安全契约；真实 Agent 行为则在新上下文中按照 [`evals`](evals/README.md) 协议评估。

更多资料：[架构](docs/architecture.md)、[Career State](docs/career-state.md)、[评测方法](docs/evaluation.md)、[迁移指南](docs/migration.md)、[更新记录](CHANGELOG.md)。

## V1 范围

V1 聚焦职业资产和业务/技术面试准备。它不包含主动职位搜索、自动投递、Offer 对比、薪资谈判、算法题、在线编程或笔试。
