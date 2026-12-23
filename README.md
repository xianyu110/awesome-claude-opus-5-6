<div align="center">

# ✨ Awesome Claude Opus 5.6

**最全 Opus 5.6 中文实战目录 · 案例 / 提示词 / 基准 / 模型路由 / 可运行示例**

[![Agent Skills](https://img.shields.io/badge/Curated-2026--12--22-8b5cf6)](#-为什么是-opus-56)
[![Artificial Analysis](https://img.shields.io/badge/AA%20Intelligence-65.0%20%231-e11d48)](#-热度与榜单)
[![TryAllAPI 实测](https://img.shields.io/badge/TryAllAPI-17.9%E4%BA%BF%E8%B0%83%E7%94%A8-059669)](#-实测入口--tryallapi)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[中文](#-中文) · [English](#-english) · [案例目录](#-精选案例目录) · [提示词](#-可直接复用的提示词) · [模型路由](#-模型路由)

</div>

---

## 🇨🇳 中文

> ### 🚀 在哪里用（已实测可用）
>
> - **TryAllAPI 统一入口**：<https://tryallapi.com/> （OpenAI 兼容，`https://tryallapi.com/v1`；国内节点 `https://api.tryallapi.com/v1`）
> - **Opus 5.6 实测专页**：[claude-opus-5-6 模型页（价格 / 分组倍率 / 接口）](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)
> - **278 模型实测汇总**：<https://xianyu110.github.io/tryallapi-hub/> ｜ [全部模型索引](<https://xianyu110.github.io/tryallapi-hub/#全模型索引>)

### 为什么是 Opus 5.6

2026-12-22，Anthropic 同时发布 **Claude Opus 5.6** 与 **Claude Sonnet 5.6**，并把 Sonnet 5.6 下放为免费版默认。Opus 5.6 在 Artificial Analysis 智能指数 v5.1 中以 **65.0 分登顶**，比 Opus 5.5 提升约 10 分；发布当天即成为 TryAllAPI 站内调用量最高的新模型之一（**17.9 亿**次调用统计口径）。

它最出圈的不是单一跑分，而是**「用代码直接生成可修改的视频 / 3D / 运行环境」**这一类端到端创作能力：后期改一个数字、改一段参数即可重新渲染，而不是重跑一次不可编辑的生成。

### 速览（TryAllAPI 站内实测口径）

| 模型 ID | 厂商 | 上架日期 | 站内 unit_price | 分组倍率(入/出) | 能力标签 | 实测专页 |
|---|---|---|---:|---|---|---|
| `claude-opus-5-6` | Anthropic | 2026-12-22 | $4 | 2 / 5 | 对话,工具,识图,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html) |
| `claude-sonnet-5-6` | Anthropic | 2026-12-22 | $2 | 1 / 5 | 对话,识图,工具,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html) |
| `claude-haiku-5-5` | Anthropic | 2026-10-08 | $0.1 | 0.05 / 5 | 对话,识图,思考,工具,1M,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/claude-haiku-5-5.html) |
| `claude-fable-5-2` | Anthropic | 2026-11-10 | $8 | 4 / 5 | 对话,识图,工具,1M | [查看](https://xianyu110.github.io/tryallapi-hub/models/claude-fable-5-2.html) |

> 计费口径：实际扣费 = 表中 `unit_price` × 令牌分组倍率；购买分组不同单价不同，以 [模型实测专页](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html) 和调用当日页面为准。上表为 2026-12-23 快照。

### 热度与榜单

| 来源 | 结果 | 口径说明 |
|---|---|---|
| Artificial Analysis 智能指数 v5.1（12-22） | **Opus 5.6 65.0 第 1**；Fable 5.2 62.0；GPT-6.3 Astra 61.0；Sonnet 5.6 59.0 | 客观评测综合分 |
| LMArena 人类偏好（12-23） | 文本对话 GPT-6.3 Astra 1552 第 1；Agent 综合 Claude Fable 5.2 1449 第 1 | 盲测人类偏好，**与客观榜第一名不同** |
| TryAllAPI 站内调用量 | `claude-opus-5-6` 17.9 亿、`claude-sonnet-5-6` 2.03 亿 | 真实调用热度，非榜单 |

### 精选案例目录

| # | 场景 | 做法 / 关键提示 | 来源 |
|---|---|---|---|
| 1 | 红杉林 → 针叶 → 原子「一镜到底」 | 让模型自写程序渲染连续尺度镜头，画面角落显示动态比例尺 | [Anthropic 演示 / 凤凰科技报道](https://tech.ifeng.com/c/8z3cJqKAfYC) |
| 2 | 20 秒「糖浆浇松饼」纯代码视频 | 要求分别编写流体模拟与光照着色两套程序，零外部素材 | 同上 |
| 3 | 10 分钟在浏览器造可跑 Linux 的虚拟电脑 | 5 次尝试成功 3 次；放宽到 12 小时开机仅 35 秒（Opus 5.5 需 2 分钟） | 同上 |
| 4 | 贷款协议历次修订与附件交叉审计 | 查遍所有修订与附件，发现对外披露与协议不一致（Opus 5.5 未发现） | 同上（Hebbia 测试） |
| 5 | Claude 3D Builds 建模 | 用自然语言描述尺寸与零件，产出可旋转、拆解、改尺寸的 3D 模型 | 同上 |
| 6 | 网页设计稿 2px 差异修复（Sonnet 5.6） | 对照设计稿逐像素找差异并直接改代码 | 同上 |
| 7 | 财报/多公司对比（Sonnet 5.6） | 真实投资问题表现与 Opus 5.5 相当，耗时约一半 | 同上（Samaya 测试） |
| 8 | 编程与 Agent 工作流 | 遵守项目约定、自检失败后自动换方案；复杂任务用 Opus 5.6，日常批量用 Sonnet 5.6 | [TryAllAPI 模型描述](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html) |

### 可直接复用的提示词

完整 8 条（代码视频 / 3D 建模 / 浏览器虚拟机 / 合同附件审计 / 设计稿对齐 / 深度研报 / 自检循环 / 模型分工）见 [examples/prompts.md](examples/prompts.md)。

### 模型路由

| 任务类型 | 推荐模型 | 理由 |
|---|---|---|
| 复杂代码、长文档审计、代码生成视频/3D | [claude-opus-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html) | AA 65.0 第 1，深度推理与长链路任务最强 |
| 高性价比 Agent、前端对齐、日常编程 | [claude-sonnet-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html) | AA 59.0，$4/1M，综合接近三个月前 Opus 5.5 |
| 大批量分类、摘要、初筛 | [claude-haiku-5-5](https://xianyu110.github.io/tryallapi-hub/models/claude-haiku-5-5.html) | $0.1/1M，站内 56.4 亿调用 |
| 人类偏好型 Agent / 创意作品 | [claude-fable-5-2](https://xianyu110.github.io/tryallapi-hub/models/claude-fable-5-2.html) | LMArena Agent 综合榜首 1449 |

### 快速上手

```bash
export TRYALLAPI_KEY="你的密钥"
pip install openai
python examples/call_opus56.py
```

或使用 curl：

```bash
curl https://tryallapi.com/v1/chat/completions \
  -H "Authorization: Bearer $TRYALLAPI_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-opus-5-6","messages":[{"role":"user","content":"用一段 Python 生成可编辑的 3D 场景并说明参数"}]}'
```

### 实测入口 / TryAllAPI

- 📊 [278 个在架模型实测汇总（含本模型专页与 8 张实操截图）](https://xianyu110.github.io/tryallapi-hub/)
- 🔎 [claude-opus-5-6 实测专页](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)
- 🔎 [claude-sonnet-5-6 实测专页](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)
- 🌐 [TryAllAPI 模型广场](https://tryallapi.com/pricing)

### 参考来源

1. [Anthropic 发布 Opus 5.6 / Sonnet 5.6 与 3D Builds（凤凰科技，2026-12-22）](https://tech.ifeng.com/c/8z3cJqKAfYC)
2. [Artificial Analysis 智能指数 v5.1（12-22 更新）](https://integrated-intelligence.pro/benchmarks?lang=en)
3. [Arena AI 大模型排行榜中文镜像（12-23 同步）](https://arena.atease.dev/?tab=overview)
4. [TryAllAPI 实测数据快照](https://xianyu110.github.io/tryallapi-hub/)

<!-- RELATED:START -->
## 🔭 同类仓库（每日自动更新）

> 由 GitHub Actions 每天检索 GitHub 同类公开仓库（命中关键词：claude, opus, sonnet, haiku, fable, anthropic），按星标排序自动更新；最近更新：**2026-12-23**。完整 30 个仓库数据见 [`related.json`](related.json)。

| 仓库 | 星标 | 语言 | 简介 |
| --- | ---: | --- | --- |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 327,262 | JavaScript | The agent harness performance optimization system. Skills, instincts, memory, security, and res… |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 242,808 | — | A single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observa… |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 113,609 | JavaScript | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram typ… |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 82,127 | Python | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflo… |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 72,264 | CSS | Anti-AI-slop design skill for Claude Code, Cursor, and Codex. |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 67,967 | JavaScript | Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth en… |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 61,585 | Python | Academic Research Skills for Claude Code: research → write → review → revise → finalize |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,499 | Python | Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,00… |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 60,592 | Python | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code… |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 54,584 | Python | 3,913+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds lo… |
| [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat) | 48,523 | TypeScript | The open-source, self-hosted AI platform. Unified access to OpenAI, Claude, Gemini, DeepSeek, l… |
| [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | 46,730 | PowerShell | Reverse Engineering / Authorized Penetration Testing / Security Research Skill Router Pack AI-p… |
| [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | 44,175 | Shell | Turn Claude Code into a full game dev studio — 49 AI agents, 75 workflow skills, and a complete… |
| [wshobson/agents](https://github.com/wshobson/agents) | 44,057 | Python | Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity… |
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 32,409 | JavaScript | A toolbox of film styles made in code for Claude Code: 99 ready to use, and your own. Each styl… |
| [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | 27,481 | Shell | A collection of 100+ specialized Claude Code subagents covering a wide range of development use… |
| [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | 18,107 | — | A growing collection of viral videos made with Claude Opus 5.5 and the prompts behind them. Wat… |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 17,577 | Python | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game development skills for G… |
| [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) | 16,179 | — | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflo… |
| [NoeFabris/opencode-antigravity-auth](https://github.com/NoeFabris/opencode-antigravity-auth) | 11,178 | TypeScript | Enable Opencode to authenticate against Antigravity (Google's IDE) via OAuth so you can use Ant… |

_表格仅展示前 20 个，其余见 [`related.json`](related.json)。_

> 收录规则：非 fork、未归档、未命中排除词；想新增或剔除仓库，欢迎通过 [Issue 表单](https://github.com/xianyu110/awesome-claude-opus-5-6/issues/new?template=contact.yml) 反馈。
<!-- RELATED:END -->

### 联系与免责

本仓库为**非官方**社区整理，与 Anthropic 无关；榜单与价格随时间变化，请以官方文档及调用当日页面为准。反馈请使用 [GitHub Issue 联系表单](https://github.com/xianyu110/awesome-claude-opus-5-6/issues/new?template=contact.yml)，请勿提交真实 API Key。

---

## 🇬🇧 English

A curated, non-official directory of **Claude Opus 5.6** (released 2026-12-22): real demos, reproducible prompts, benchmark context, model routing, and runnable OpenAI-compatible examples.

- **Why it matters**: scored **65.0 (#1)** on the Artificial Analysis Intelligence Index v5.1, with standout code-driven video / 3D rendering, an in-browser Linux VM built in 10 minutes, and long-document attachment cross-checking.
- **Verified access**: [claude-opus-5-6 model page](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html) · [278-model verified hub](https://xianyu110.github.io/tryallapi-hub/) · `base_url=https://tryallapi.com/v1`
- **Contents**: [case directory](#-精选案例目录) · [8 prompts](examples/prompts.md) · [runnable example](examples/call_opus56.py) · [structured benchmark data](data/benchmarks.json)
- **Contact**: [GitHub Issue form](https://github.com/xianyu110/awesome-claude-opus-5-6/issues/new?template=contact.yml) (no email, no API keys).
