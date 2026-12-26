# 贡献指南：怎么补一条免费额度

直接编辑 `data/offers.yml`，每条 offer 一个 YAML 项。**描述尽可能带官方控制台链接 + 一手截图/文档页**，机器人每周复核探活。

## 模板

```yaml
  - id: <kebab-case-唯一id>            # 如 moonshot-kim
    provider: <品牌显示名>
    website: <控制台入口 URL>
    docs: <限额/定价文档 URL>
    region: 中国大陆可直连 | 全球(需梯子) | 全球
    signup: <用 1-2 句话讲清注册步骤>
    models:
      - 模型A
      - 模型B
    offer:
      type: 免费层 | 试用金 | 签到积分 | 一次性赠送 | 限时活动
      requests_day: 1000            # 可选
      tokens_day: 200000            # 可选
      tokens_month: 1000000000      # 可选
      credits_usd: 5                # 可选（一次性赠金）
      credits_cny: 18               # 可选（人民币券）
      signup_tokens: 20000000       # 可选（注册送 token）
      checkin_tokens_day: 100       # 可选（每日签到送 tokens）
      points_monthly: 500           # 可选（积分制：月包）
      points_daily: 100             # 必填（签到积分：每日积分，务必写明数字）
      points_weekly: 4000           # 可选（周口径实际积分，如第 4/7 天翻倍）
      daily_points_unofficial: true # 可选（每日积分为第三方估计、官方未公布）
      valid_months: 1               # 试用金摊销月数
      expiry: null                  # 或 "2026-12-31"
    restrictions: <并发/商用/实名/网络等限制>
    est_usd_per_mtok: 0.30          # 折算用的官方付费价
    value_override_usd: null        # 特殊公价时人工指定
    verified: YYYY-MM-DD
    confidence: high | medium | low
    notes: <可选的上下文，比如旧政策何时改>
```

## 估值口径

- 折算月价值 = 白嫖 tokens 量 × `est_usd_per_mtok`（填官方付费价）；
- 一次性赠送金：`valid_months` 摊销（默认 1 月，永久额度用 notes 说明）；
- 签到积分制：`points_daily × 30`；有 `points_weekly` 时改用 `points_weekly × 4.345`（更接近实际，避免低估）；纯积分制（单位非 tokens）估值为 0 并解释。
- `type: 签到积分` 的条目必须写明每日积分；官方未公布、仅第三方估计时填 `daily_points_unofficial: true`，渲染为「约 N 点/日」。

## 信源要求

- **high（✅双源）**：官方文档 + 任一第三方佐证；
- **medium（☑️单源）**：仅官方可查；
- **low（⚠️待核）**：口述/未验证，标注需要补什么。

## 冲突怎么办

如果你发现表格里某行已过期（比如 Cerebras 的 Free Trial 政策），直接改 `data/offers.yml` 对应字段 + 更新 `verified`，PR 标题写 `[update] <id>`。

## 手工补充段落（`data/manual.yml`）

有些信息抓不到公开静态页：**库主自己的邀请链接**、只有登录后在账号页才看得到的额度数字。这类内容不进 `data/offers.yml`（避免和自动核查口径混在一起），而是写进 `data/manual.yml`，渲染到中英 README 顶部的「手工补充」段落。

- 每条填 `provider / kind / detail_zh / detail_en / invite_url / verify_url / evidence`；`kind` 取 `referral`（邀请返积分）或 `offer`（额度事实）。
- **必须写清证据口径**：官方页直证就写官方页原文要点；账号页实测就标「账号实测」，并且**不要**为它折算美元价值。
- 每日扫描同样会探活 `verify_url` / `invite_url`，失效条目在段落里标 ⚠️，状态记入 `data/scan-state.json` 的 `manual` 段；改完直接提 PR，无需手动改 README（`<!-- MANUAL-START/END -->` 之间由 `src/manual.py` 生成）。
- 若某厂商的邀请规则本身是公开可查的，顺手补进该条目的 `restrictions`（简短，89 字符内可见）并把邀请页加到 `data/sources.yml` 的 `official`，这样排行表的「官方信源」列会直接带上链接。
