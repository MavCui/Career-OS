# Career OS

面向高标准 AI 职业发展的 Agent Skills 系统。

[English](README_EN.md) | [架构](docs/architecture.md) | [评测方法](docs/evaluation.md) | [迁移指南](docs/migration.md)

Career OS 把零散的简历、项目材料、JD 和面试反馈组织成一套可验证、可复用、可持续训练的职业资产。它由一个总路由、一个共享事实协议和十个专业 Skill 组成。每个 Skill 可以独立调用，也可以沿完整链路自动协作。

它不负责搜索职位、自动投递、薪资谈判或算法考试。它负责把候选人真实做过的事挖深、讲清，并确保简历、Story Bank 和面试表达使用同一套事实。

## 核心原则

- **默认升维：** Agent 主动用行业最佳实践识别项目中的高价值深挖点。
- **确认后晋升：** 行业推演和候选 Claim 必须经用户确认，才能成为正式履历事实。
- **动态校准：** 岗位评价模型来自用户提供的 JD、公司和最新研究，不套固定国家或岗位权重。
- **一套事实：** Profile、项目、故事、简历和面试表达共享稳定 Claim 与证据边界。
- **模式隔离：** 训练、正式模拟和真实面试速答有不同的交互与反馈规则。

## 系统结构

```mermaid
flowchart TD
  U["User request and materials"] --> R["career-os-router"]
  R --> C["career-state-protocol"]
  C --> A["Career assets"]
  C --> T["Target opportunity"]
  C --> I["Interview execution"]
  A --> P["Profile / Project / Story Bank"]
  T --> J["JD research / Resume / Prep"]
  I --> M["Answer / Mock / Live / Debrief"]
  M --> C
```

## Skills

| Skill | 负责内容 |
|---|---|
| [`career-os-router`](skills/career-os-router/SKILL.md) | 识别用户状态，调用最小必要 Skill 组合并推进到确认点。 |
| [`career-state-protocol`](skills/career-state-protocol/SKILL.md) | 管理证据、Claim、冲突、事实晋升和跨 Skill 一致性。 |
| [`career-profile-builder`](skills/career-profile-builder/SKILL.md) | 建立 Career Profile、能力矩阵、定位、表达边界和缺口。 |
| [`project-deep-dive`](skills/project-deep-dive/SKILL.md) | 生成 Deep-Dive Map，把项目补到可防守的产品与技术深度。 |
| [`story-bank-builder`](skills/story-bank-builder/SKILL.md) | 以能力覆盖和证据强度构建 Story Bank。 |
| [`jd-company-research`](skills/jd-company-research/SKILL.md) | 研究具体 JD、公司与产品，生成动态 Target Model。 |
| [`resume-builder`](skills/resume-builder/SKILL.md) | 生成通用或定向简历内容，完成 Claim 与 ATS 内容审计。 |
| [`interview-prep`](skills/interview-prep/SKILL.md) | 生成轮次化问题地图、故事映射和训练计划。 |
| [`answer-coach`](skills/answer-coach/SKILL.md) | 优化单题口语表达、长度梯度和追问防守。 |
| [`mock-interview`](skills/mock-interview/SKILL.md) | 运行逐题训练或不中断的正式模拟面试。 |
| [`live-interview`](skills/live-interview/SKILL.md) | 在真实面试中优先给出立即可说的短答案。 |
| [`interview-debrief`](skills/interview-debrief/SKILL.md) | 捕获现场记忆，复盘表现并回写长期状态。 |

## 典型链路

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

总路由默认自动推进，只在三处停下：Deep-Dive Map 范围选择、高风险 Claim 确认、正式产物发布。

## 安装

仓库遵循通用 Agent Skills 目录结构。将 `skills/` 下需要的目录安装到运行时的 Skill 目录。使用任何专业 Skill 时都应同时安装 `career-state-protocol`；需要统一入口时安装全部 Skill 和 `career-os-router`。

Codex 示例：

```bash
git clone https://github.com/ZhanlinCui/Career-OS.git
cp -R Career-OS/skills/* ~/.codex/skills/
```

其他 Agent Runtime 使用其对应的 Skill 目录即可。核心 Skill 不依赖 Notion、特定文件格式或单一模型供应商。

## 使用示例

```text
帮我建立 Career Profile，主动发现需要补齐的能力和证据。

这是我的项目材料。先给 Deep-Dive Map，再逐项追问我。

这是 JD、公司和简历。研究岗位后生成面试准备包。

正式模拟面试，五题，中途不要反馈。

我正在面试，帮我用 30 秒回答这个问题。
```

## 评测

```bash
python3 -m unittest discover -s tests -v
```

仓库同时提供匿名 Fixtures、压力场景、硬失败规则和人工评分 Rubric。静态测试验证结构、引用、路由和关键安全契约；真实 Agent 性能需要在新上下文中运行 [`evals`](evals/README.md) 场景。

## 当前边界

V1 聚焦 AI 产品、Agent、AI 系统、Applied AI、FDE 和解决方案等岗位的职业资产与业务/技术面试。算法题、在线编程、笔试、主动职位搜索、投递、Offer 和薪资不在范围内。
