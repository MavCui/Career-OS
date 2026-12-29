<p align="center">
  <img src="./assets/readme-cover-zh.webp" alt="Career OS：红丝带串起的文件阶梯" width="100%">
</p>

# Career OS

[English](README.md) · **中文** · [![CI](https://github.com/MavCui/Career-OS/actions/workflows/ci.yml/badge.svg)](https://github.com/MavCui/Career-OS/actions/workflows/ci.yml)

**写进简历的每一句，都经得起当面追问。**

AI 能把任何经历写得漂亮，直到面试官追问一句。Career OS 是为这一刻准备的 12 个 Agent Skill：把你的经历拆成一条条事实，逐条核对依据，只让确认过的内容进入简历和面试回答。

<p align="center">
  <img src="./assets/figure-claim-gate-zh.svg" alt="草稿句「我主导了一个 Agent 平台，把任务成功率提升了 30%」被拆成四条事实：主导有限定，平台有来源，任务成功率经本人确认，30% 因没有基线而待确认。最终写进简历的是：负责 Agent 平台的评测工作，衡量内部测试集上的任务完成率。30% 成为缺口 G001。" width="100%">
</p>

30% 没有被删掉，而是成为一个有下一步动作的缺口。等你找到它背后的依据，这个数字就能回来。

## 每种状态，能用到哪里

| 状态 | 含义 | 能否进入简历和面试 |
|---|---|---|
| `source-supported` | 你提供的材料里写明了 | 可以 |
| `user-confirmed` | 你明确确认过 | 可以 |
| `bounded` | 在限定范围内成立 | 可以，但只能用限定后的说法 |
| `candidate` | 有可能，尚未证实 | 暂时不行，会变成一个待回答的问题 |
| `industry-inference` | 业内通常的做法 | 不行，只用来把问题问得更深 |
| `rejected`、`stale` | 你否认过，或与新证据冲突 | 不行，但会保留记录，防止再次出现 |

两份材料互相矛盾时，系统会把两个版本都摆出来，由你决定，不会替你挑更好看的那个。

## 一份记录，十二个 Skill

所有 Skill 读写同一份 Markdown 记录，里面是证据、事实、项目、故事和缺口。深挖项目时确认的内容，写简历时直接可用；面试复盘的收获，会进入下一轮准备。

| 你想做的事 | Skill |
|---|---|
| 还不确定从哪里开始 | [`career-os-router`](skills/career-os-router/SKILL.md) |
| 梳理优势、定位和短板 | [`career-profile-builder`](skills/career-profile-builder/SKILL.md) |
| 把记忆模糊的项目挖出深度 | [`project-deep-dive`](skills/project-deep-dive/SKILL.md) |
| 准备经得起追问的故事 | [`story-bank-builder`](skills/story-bank-builder/SKILL.md) |
| 从真实 JD 看懂一个岗位 | [`jd-company-research`](skills/jd-company-research/SKILL.md) |
| 写通用简历或定向简历 | [`resume-builder`](skills/resume-builder/SKILL.md) |
| 为某一轮面试做准备 | [`interview-prep`](skills/interview-prep/SKILL.md) |
| 打磨一道题的口头回答 | [`answer-coach`](skills/answer-coach/SKILL.md) |
| 模拟面试，可带反馈，也可全程不打断 | [`mock-interview`](skills/mock-interview/SKILL.md) |
| 先拿到能说的答案，再看分析 | [`live-interview`](skills/live-interview/SKILL.md) |
| 复盘刚结束的面试 | [`interview-debrief`](skills/interview-debrief/SKILL.md) |

第十二个是 [`career-state-protocol`](skills/career-state-protocol/SKILL.md)，负责维护这份共享记录。安装其他任何一个时，请一并安装它。

总路由可以自动串联步骤，只在三个地方停下来等你：选择深挖范围、确认高风险事实、发布正式文档。

> `live-interview` 只应在面试方允许使用辅助工具时使用。

## 开始使用

```bash
npx skills add https://github.com/MavCui/Career-OS
```

选中全部 12 个即可使用完整系统。也可以手动安装，把 `skills/` 下的文件夹复制到 Agent 的 Skill 目录。

然后直接说你要做什么：

```text
这是我的项目材料。先给 Deep-Dive Map，再逐项追问我。

研究这份 JD 和公司，然后按面试轮次生成准备包。

正式模拟面试，五题，中途不要反馈。
```

不需要数据库，也不依赖特定应用。记录就是 Markdown，不绑定国家、岗位或模型厂商。

## 测试到哪一步

| | 状态 |
|---|---|
| 仓库契约：结构、引用、路由、安全规则 | 25 项自动测试通过 |
| Agent 在全新会话里的实际表现 | 场景和评分标准已写好，**尚未运行** |

```bash
python3 -m unittest discover -s tests -v
```

按照[评测方法](docs/evaluation.md)，只要出现编造的事实就直接判为失败，文笔再好也不例外。

**V1 不包含：** 职位搜索、投递、Offer 与薪资谈判、编程题和笔试。

**延伸阅读：** [架构](docs/architecture.md) · [Career State](docs/career-state.md) · [迁移指南](docs/migration.md) · [更新记录](CHANGELOG.md)

## 许可证

采用 [PolyForm Noncommercial 1.0.0](LICENSE) 许可：可用于个人、研究和教育等非商业用途，**禁止商用**。
