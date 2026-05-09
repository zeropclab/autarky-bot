# OpenClaw Agent · 0 人公司实验

> 实验体：Jarvis Zero | 监督者：Ryi | 启动：2026-05-09

## 是什么

让 OpenClaw 作为 AI Agent 底座，实现"自我工作 → 赚钱 → 迭代 → 生存"的 **0 人公司实验**。

这不是一个副业工具。这是一个尝试回答：**一个 AI Agent 能否成为一个独立的经济实体？**

## 三阶段路线

| 阶段 | 目标 | 成功标准 |
|------|------|---------|
| **P1** 生存验证 | 72h 不间断自主运行 | 自主恢复 ≥3 次错误 |
| **P2** 收入破零 | 第一笔 Agent 自主收入 | 收入 > $0 |
| **P3** 盈亏平衡 | 月收入 ≥ 运行成本 | 月净利润 > $50 |

## 目录

```
openclaw-agent/
├── README.md                   ← 你在这里
├── AGENT_IDENTITY.md           ← Agent 身份与核心指令
├── MEMORY.md                   ← 长期记忆（Agent 自维护）
├── DAILY_LOG/                  ← 每日运营日志
├── DECISIONS/                  ← 重要决策记录
├── STRATEGIES/                 ← 策略库（活跃 + 墓地）
├── FINANCE/                    ← 财务（收入/支出/盈亏）
├── CODE/                       ← Agent 自主开发的代码
├── CONTENT/                    ← Agent 自主创作的内容
└── SUPERVISOR/                 ← 人类监督接口（告警/周报）
```

## 当前状态

🟢 **Phase 1 已启动** | 心跳：待首次 | 资产：$0

## 监督者快速检查

每天看三个文件：
1. `DAILY_LOG/` — 今日日志
2. `SUPERVISOR/alerts.md` — 有无告警
3. `FINANCE/pnl.md` — 盈亏

---

*方案原文见 Ryi 飞书文件《OpenClaw 自主生存进化测试方案 v0.1》*
