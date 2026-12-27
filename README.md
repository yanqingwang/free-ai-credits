# Free AI Credits / 全球大模型厂商「免费 Token / 免费额度 / 签到积分」白皮书

> **English**: An open-source, **daily-auto-verified** database of free API credits from global LLM vendors (intl + CN) — free tiers, signup grants, daily check-in points, limited-time promos. Each offer lists models, **continuing-vs-one-time USD value**, signup path, restrictions and validity. **PRs welcome for new vendors / corrections.** (Up to **50** tracked vendors; English table first, Chinese table below.)
>
> **中文**：一个**开源、每日自动核查**的数据库：扫描全球大模型厂商（国内 + 海外）官方渠道里能白嫖的 API 额度——免费层、注册赠送金、每日签到积分、限时活动；标注模型、**持续/一次性双轨价值**、注册方法、限制条件、有效期。**PR 欢迎补充新厂商 / 更正数字。**（当前收录最多 **50** 家，英文表在前、中文表在后。）

**Language / 语言切换：[中文](README.md)（本页） · [English](README_EN.md)**

<!-- MANUAL-START -->
## 🤝 手工补充：邀请返积分与账号实测额度

_2026-12-27 · [`data/manual.yml`](data/manual.yml)_

以下条目由库主手工维护（无法从公开静态页抓取）。每次每日扫描会探活其中的链接，失效会在此标 ⚠️；`data/manual.yml` 是唯一数据源。

- **商汤小浣熊（办公小浣熊，raccoon）** · 邀请返积分
    - 邀请方：每成功邀请 1 人最高 **+3,000 积分**（库主账号口径拆分为受邀者注册得 1,500、其完成后续任务再得 1,500）。受邀方：新人任务最高 **+12,000 积分**（注册 3,000 + 首次登录桌面端 3,000 + 首次登录移动端 3,000）
    - 我的邀请链接: [https://xiaohuanxiong.com/en/events/refer?code=40a68f44e06145eb8aa20a546c54eaa5](https://xiaohuanxiong.com/en/events/refer?code=40a68f44e06145eb8aa20a546c54eaa5)
    - 可核查页: [https://xiaohuanxiong.com/en/events/refer](https://xiaohuanxiong.com/en/events/refer)
    - 证据口径: 浏览器实测官方邀请页（curl 被 WAF 拦为 403）：「Earn up to 3,000 more credits for each new user you successfully invite / +3000 credits / friend」与「Complete newcomer tasks to earn up to 12,000 credits」均为页面原文；1,500 + 1,500 拆分来自库主账号记录
    - ℹ️ CI 被 WAF 拒（需浏览器）: `verify_url:https://xiaohuanxiong.com/en/events/refer (HTTP 403, needs a browser)`
    - ℹ️ CI 被 WAF 拒（需浏览器）: `invite_url:https://xiaohuanxiong.com/en/events/refer?code=40a68f44e06145eb8aa20a546c54eaa5 (HTTP 403, needs a browser)`
- **腾讯 WorkBuddy（workbuddy.cn）** · 邀请返积分
    - 邀请方：**每位好友最多助力 +650 积分**；受邀方：**首次注册得 2,000 新人积分**。官方提示不能使用自己的邀请码
    - 我的邀请链接: [https://www.workbuddy.cn/events/invitee/?inviteCode=dnsz9y4ep40&fromSource=invite_general](https://www.workbuddy.cn/events/invitee/?inviteCode=dnsz9y4ep40&fromSource=invite_general)
    - 可核查页: [https://www.workbuddy.cn/events/invitee/](https://www.workbuddy.cn/events/invitee/)
    - 证据口径: 浏览器实测邀请页原文：「首次注册，你可得 2000 新人积分」「每位好友最多助力您获得 650 积分」；据此修正排行表原记的「邀请 500/人」
- **Trae CN（字节，AI IDE 国内版）** · 邀请返积分
    - 邀请人：每次有效邀请 **+500 通用积分**，当期年度报告活动**累计封顶 2,500（最多 5 人）**；受邀方：新人欢迎礼三选一（瑞幸 21 元券 / 15 元券 / **500 通用积分**），另享新用户 1,500 积分礼包。有效邀请须**经专属链接首次注册并登录 TRAE 桌面端**，老用户不计；积分自发放起 **31 天**有效
    - 我的邀请链接: [https://annual.trae.guru/annual-report/2026?invite_code=DTAW9AX84LZS](https://annual.trae.guru/annual-report/2026?invite_code=DTAW9AX84LZS)
    - 可核查页: [https://docs.trae.cn/ide_invite-new-users-to-earn-credits-for-trae](https://docs.trae.cn/ide_invite-new-users-to-earn-credits-for-trae)
    - 证据口径: 规则来自官方活动页浏览器实测；邀请入口域名为活动专用微站 `annual.trae.guru`（非 trae.cn），已四重核验归属：① 官方论坛 forum.trae.cn/t/topic/616775 直接以「入口：TRAE 2026 年度报告」链接该域；② DNS 走 bytedns3.com（字节 DNS 平台，与 www.trae.cn 同）；③ DigiCert 通配符证书 *.trae.guru，2026-11-19 签发早于 12-23 活动；④ 页面机制（年度报告/查看海报/我的邀请/瑞幸咖啡）与 docs.trae.cn 条款逐条吻合。个人奖励查看位置：app 内【用量管理 → 奖励积分 → 邀请奖励】
- **讯飞 Loomy（loomy.xunfei.cn）** · 额度（账号实测）
    - **长期积分 12,000 = 注册奖励 2,000 + 新手任务 10,000**（8 项：发消息 500、配置远程控制 1,000、设置定时任务 1,000、选择技能并发送 1,000、创建第一个搭子 1,500、技能广场安装技能 1,500、生成 PPT 1,500、分享搭子 2,000）；另有**每日积分池**（账号页「今日可用积分」实测 999/1,000）；点值锚：官方加油包 5,000 积分 ¥19.90 → ¥0.00398/积分
    - 可核查页: [https://loomy.xunfei.cn](https://loomy.xunfei.cn)
    - 证据口径: 库主已登录账号页实测（loomy.xunfei.cn/profile/usage 积分明细 9 笔 + 购买积分页）；**未见任何「每日签到 2,000」入口或到账记录**，每日池实测为 1,000 上限，故此前口述的「注册永久 12,000 + 每日签到 2,000」已按账户证据修正
    - ℹ️ CI 网络不可达（非死链）: `verify_url:https://loomy.xunfei.cn (unreachable from CI)`
<!-- MANUAL-END -->

## 🏆 免费 Token 排行（折算月价值）

<!-- AUTO-TABLE-START -->
_2026-12-27 自动重建 · 数据定义于 [`data/offers.yml`](data/offers.yml)_ · 🤝 = 库主手工核实（浏览器/登录态账户页直证），此类条目置顶，组内仍按价值排序

| # | 厂商 | 国家/开源/评分 | 类型 | 较昨日 | 免费内容（模型） | 持续价值(USD/月) | 一次性价值(USD) | 注册方式 | 限制条件 | 有效期 | 官方验证 | 第三方验证 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 🤝 [腾讯 WorkBuddy 国内版（workbuddy.cn）](https://www.workbuddy.cn) | 中国 · 闭源 | 签到积分 | 无变化 | ✅ 签到积分：签到 100 点/日 + 注册赠 2,100 点 + 500 点/月｜模型：DeepSeek, GLM, MiniMax, 混元 Hy（限免）等国内池｜🎁 邀请：邀请最高 650/人、受邀注册得 2,000 | $**105/月**<br>_(500 月包+100×30 签到) × $0.03/点 · 注册赠 2,100 点 × $0.03/点_ ⏳ | $**63** | workbuddy.cn / codebuddy.cn 手机号或微信注册；与 CodeBuddy 同账号积分共享 | 积分制用量单位；付费标准 ¥99/高级 ¥199/旗舰 ¥999 每月；两站（cn/ai）签到与额度为独立体系；师生认证 +1000、邀请最高 650/人、受邀注册得 2,000 | 长期有效 | ✅ [www.workbuddy.cn](https://www.workbuddy.cn/docs/workbuddy/Pricing)<br>✅ [www.workbuddy.cn](https://www.workbuddy.cn/events/invitee/)<br>✅ [cloud.tencent.com](https://cloud.tencent.com/document/product/1749/126592) | 📄 [developer.cloud.tencent.com](https://developer.cloud.tencent.com/article/2758098)<br>📄 [m.toutiao.com](http://m.toutiao.com/group/7696519348311065151/) |
| 2 | 🤝 [Trae CN（字节，AI IDE 国内版）](https://www.trae.cn) | 中国 · 闭源 | 签到积分 | 无变化 | ✅ 签到积分：签到 100 点/日 + 注册赠 4,000 点 + 500 点/月｜模型：豆包 Seed 系（Seed-Code/2.1-Pro）, DeepSeek-V4.1, GLM-5.3, Kimi-K3, Qwen3.8, MiniMax-M3 等国产池｜🎁 邀请：邀请 500/人、当期封顶 2,500（5 人）、积分 31 天有效 | $**24.5/月**<br>_(500 月包+100×30 签到) × $0.007/点 · 注册赠 4,000 点 × $0.007/点_ ⏳ 🔒 | $**28** | trae.cn 手机号注册下载，不支持国际版账号登录 | 2026-08 起从速通次数制改积分制（非无限量）；500 积分/月为登录当月**自动到账**、月底失效不滚存；每日签到为独立手动机制；免费档高峰排队、云任务并行 2；Seed-… | 长期有效 | ✅ [www.trae.cn](https://www.trae.cn/pricing)<br>✅ [docs.trae.cn](https://docs.trae.cn/ide_invite-new-users-to-earn-credits-for-trae)<br>✅ [forum.trae.cn](https://forum.trae.cn/t/topic/616775)<br>✅ [docs.trae.cn](https://docs.trae.cn/ide_plans-and-billing)<br>✅ [docs.trae.cn](https://docs.trae.cn/ide_models) | 📄 [forum.trae.cn](https://forum.trae.cn/t/topic/15410)<br>📄 [forum.trae.cn](https://forum.trae.cn/t/topic/182787) |
| 3 | 🤝 [讯飞 Loomy（loomy.xunfei.cn）](https://loomy.xunfei.cn) | 中国 · 闭源 | 签到积分 | 🚫 新增死链 1 条 | ✅ 签到积分：签到 1,000 点/日 + 注册赠 2,000 点｜模型：账号页未公开模型清单（积分制聚合调用） | $**16.5/月**<br>_(1000×30 签到) × $0.00055/点 · 注册赠 2,000 点 × $0.00055/点_ 🚫 | $**1.1** | 注册得 2,000 积分，完成 8 项新手任务再得 10,000（长期积分合计 12,000） | 长期积分 12,000 = 注册 2,000 + 新手任务 10,000（发消息 500、远程控制 1,000、定时任务 1,000、选技能 1,000、建搭子 1,500、装技… | 长期有效 | ✅ [loomy.xunfei.cn](https://loomy.xunfei.cn/profile/usage)<br>✅ [loomy.xunfei.cn](https://loomy.xunfei.cn/profile/points) | —（本会话未直接读到第三方源） |
| 4 | 🤝 [商汤小浣熊（办公小浣熊，raccoon）](https://www.xiaohuanxiong.com) | 中国 · 部分开源 | 签到积分 | 无变化 | ✅ 签到积分：签到 300 点/日｜模型：sn-glm-5-3, sn-glm-5-3-flash, sn-deepseek-v4-1-flash-1017, sn-kimi-k3, sn-sensenova-6-8-f…｜🎁 邀请：邀请方最高 3,000/人、受邀新人任务最高 12,000 | — ⏳ 🔒 | — | 官网或客户端注册即得免费版；每日 0 点重置 300 积分 | 免费版 ¥0/永久：300 积分/日、每日 0 点重置不累计、**仅限标准模型**（升级模型需付费订阅）；一次对话约 1~5 积分，PPT 生成/深度搜索/长文档解析按算力额外计… | 长期有效 | ✅ [www.xiaohuanxiong.com](https://www.xiaohuanxiong.com/pricing)<br>✅ [xiaohuanxiong.com](https://xiaohuanxiong.com/en/events/refer) | —（本会话未直接读到第三方源） |
| 5 | [Modal](https://modal.com) | 美国 · 平台型 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：自托管任意开源模型（BYO image，如 vLLM） | $**30/月**<br>_人工指定_ ⏳ | — | GitHub/Google 一键注册，Starter 档自动享每月 $30 算力金 | $30/月按秒计费，月底清零不结转；无月费、无需信用卡 | 长期有效 | ✅ [modal.com](https://modal.com/pricing) | —（本会话未直接读到第三方源） |
| 6 | [智谱 AI BigModel（国内开放平台）](https://open.bigmodel.cn) | 中国 · 部分开源 · GLM-5.3 45 | 一次性赠送 | 无变化 | 💪 一次性赠送：注册赠 200,000,000 tokens/月 + 注册赠 20,000,000 tokens｜模型：glm-4.7-flash 等 8 款 Flash 系永久免费, glm-4-air, glm-5 全家 | $**22/月**<br>_人工指定 · 注册赠 20,000,000 tokens × $0.11/1M_ ⏳ | $**2.2** | 手机号注册即得赠包；实名认证后追加至约 2500 万 | 赠包分 3 个资源包、约 90 天有效（官方未写死，以控制台财务→资源包为准）；免费 Flash 模型并发 1；与国际 Z.ai 账号/余额完全独立不互通 | 长期有效 | ✅ [www.bigmodel.cn](https://www.bigmodel.cn/glm-coding)<br>✅ [docs.bigmodel.cn](https://docs.bigmodel.cn/cn/update/promotion) | 📄 [www.3520.net](https://www.3520.net/free-cargo/17779.html)<br>📄 [post.m.smzdm.com](https://post.m.smzdm.com/p/a6zd85dn/) |
| 7 | [Mistral La Plateforme](https://console.mistral.ai) | 法国 · 部分开源 · Mistral Large 4 38 | 免费层 | 无变化 | 🆓 免费层：1,000,000,000 tokens/月｜模型：mistral-large, mistral-medium, codestral, mistral-small, pixtral(视模型池为准) | $**15/月**<br>_人工指定_ ⏳ | — | 邮箱/Google 注册即可申请 Experiment（免费）层 API Key；是否需绑手机号以控制台为准 | 限速严格（约 1 req/s），月吞吐上限按平台平均用量池化计；不能用于生产 SLA | 长期有效 | ✅ [mistral.ai](https://mistral.ai/pricing/)<br>✅ [docs.mistral.ai](https://docs.mistral.ai/admin/billing-usage/usage-limits) | 📄 [pricepertoken.com](https://pricepertoken.com/endpoints/mistral/free)<br>📄 [www.reddit.com](https://www.reddit.com/r/MistralAI/comments/1rc8rwf/mistral_api_quota_and_rate_limits_pools_analysis/) |
| 8 | [Cerebras](https://cloud.cerebras.ai) | 美国 · 平台型 | 试用金 | 无变化 | 🎁 试用金：1,000,000 tokens/日 + $5 赠金｜模型：Llama 4 Scout/Qwen3 + 试用金可开全量模型 | $**10.5/月**<br>_1,000,000 tokens/日 × 30 × $0.35/1M · $5 一次性（摊 1 月）_ ⏳ | $**5** | 邮箱注册 cloud.cerebras.ai → 取 API Key | 试用层 5 RPM / 30K TPM / 1M tokens per hour&day；$5 一次性credits | 长期有效 | ✅ [inference-docs.cerebras.ai](https://inference-docs.cerebras.ai/support/rate-limits)<br>✅ [www.cerebras.ai](https://www.cerebras.ai/pricing) | 📄 [pricepertoken.com](https://pricepertoken.com/endpoints/cerebras/free)<br>📄 [www.reddit.com](https://www.reddit.com/r/LocalLLaMA/comments/1mfeazc/cerebras_pro_coder_deceptive_limits/) |
| 9 | [腾讯 WorkBuddy 国际版（workbuddy.ai）](https://www.workbuddy.ai) | 中国 · 闭源 | 限时活动 | 无变化 | ⏳ 限时活动：签到 30 点/日 + 注册赠 250 点 + 100 点/月｜模型：Kimi, DeepSeek, Claude 系（夜间折扣）等国际池 | $**5/月**<br>_(100 月包+30×30 签到) × $0.005/点 · 注册赠 250 点 × $0.005/点_ ⏳ | $**1.25** | workbuddy.ai 邮箱或 GitHub 注册；与 Buddy AI/CodeBuddy 国际版同账号体系 | 每日 30 为限时活动奖励非永久签到政策：官方条款明示 Limited-Time Offer、未公布结束日期；必须在 WorkBuddy/CodeBuddy 客户端发起有效会话才… | 长期有效 | ✅ [www.workbuddy.ai](https://www.workbuddy.ai/docs/workbuddy/pricing)<br>✅ [www.tencentcloud.com](https://www.tencentcloud.com/document/product/1256/77270) | 📄 [blog.51cto.com](https://blog.51cto.com/u_13544/14970518) |
| 10 | [Groq](https://console.groq.com) | 美国 · 平台型 | 免费层 | 无变化 | 🆓 免费层：1,000 请求/日 + 200,000 tokens/日｜模型：openai/gpt-oss-120b, openai/gpt-oss-20b, qwen/qwen3.6-27b, qwen/qwen3.8-27b, moonshotai/k… | $**1.8/月**<br>_200,000 tokens/日 × 30 × $0.3/1M_ ⏳ | — | 邮箱或 GitHub/Google OAuth 注册 → console.groq.com/keys 取 API Key | 组织级限速（多 key 不叠加）；200K tokens/天为主力阵容；部分模型 TPD 500K | 长期有效 | ✅ [console.groq.com](https://console.groq.com/docs/rate-limits) | 📄 [klymentiev.com](https://klymentiev.com/articles/groq-api-free-tier-limits-2026)<br>📄 [www.grizzlypeaksoftware.com](https://www.grizzlypeaksoftware.com/articles/p/groq-api-free-tier-limits-in-2026-what-you-actually-get-uwysd6mb) |
| 11 | [iFLYTEK Spark (讯飞星火)](https://www.xfyun.cn/doc/spark/HTTP调用文档.html) | 中国 · 部分开源 | 一次性赠送 | 无变化 | 💪 一次性赠送：注册赠 2,000,000 tokens｜模型：spark-v3.0, spark-lite(活动标价体系内) | $**0.69/月**<br>_注册 2,000,000 tokens 摊 12 月 × $4.17/1M_ ⏳ 🚫 | — | console.xfyun.cn 注册 → 活动页 0 元下单领取免费包 | 仅个人免费包 QPS=2；企业包 500万 tokens/1 年；到期时间未公示 | 长期有效 | ✅ [www.xfyun.cn](https://www.xfyun.cn/activities/discount) | —（本会话未直接读到第三方源） |
| 12 | [SCNet National Supercomputing (国家超算互联网)](https://www.scnet.cn/) | 中国 · 平台型 | 一次性赠送 | 无变化 | 💪 一次性赠送：注册赠 10,000,000 tokens｜模型：DeepSeek-R1, Qwen3, MiniMax-M2.5 | $**0.28/月**<br>_注册 10,000,000 tokens 摊 0.5 月 × $0.014/1M_ ⏳ | — | 注册后在活动页一键领取 | 限时活动（媒体口径 2 周）；3000万 tokens 档活动以领取页实时为准 | 长期有效 | ✅ [www.scnet.cn](https://www.scnet.cn/home/subject/hxjd/index.html) | —（本会话未直接读到第三方源） |
| 13 | [Scaleway Generative APIs](https://console.scaleway.com) | 法国 · 平台型 | 免费层 | 无变化 | 🆓 免费层：1,000,000 tokens/月｜模型：qwen3.5-397b-a17b, mistral-small-3.2-24b | $**0.18/月**<br>_1,000,000 tokens/月 × $0.18/1M_ ⏳ 🔒 | — | 注册建项目即享 Free Tier；OpenAI 兼容 endpoint | 1M 免费额度优先抵扣最贵 token；官方未确认是否每月重置，保守按一次性/月度首冲 | 长期有效 | ✅ [www.scaleway.com](https://www.scaleway.com/en/docs/generative-apis/faq/) | —（本会话未直接读到第三方源） |
| 14 | [Baidu Qianfan ModelBuilder (百度千帆)](https://cloud.baidu.com/product/qianfan.html) | 中国 · 部分开源 | 一次性赠送 | 无变化 | 💪 一次性赠送：注册赠 1,000,000 tokens｜模型：ERNIE-4.5-Turbo-128K, ERNIE-X1-Turbo-32K, DeepSeek-R1, DeepSeek-V3.1-250821, Kimi-K2-Inst… | $**0.04/月**<br>_注册 1,000,000 tokens 摊 3 月 × $0.11/1M_ ⏳ | — | 访问千帆平台同意协议，系统自动发放新用户额度 | 17 个预置模型各 100 万 tokens 独立配额；仅抵扣在线推理 | 长期有效 | ✅ [cloud.baidu.com](https://cloud.baidu.com/doc/qianfan/s/Imi2rpirg)<br>✅ [cloud.baidu.com](https://cloud.baidu.com/product/qianfan.html) | —（本会话未直接读到第三方源） |
| 15 | [OVHcloud AI Endpoints](https://www.ovhcloud.com/en/public-cloud/ai-endpoints/) | 法国 · 平台型 | 一次性赠送 | 无变化 | 💪 一次性赠送：$200 赠金｜模型：gpt-oss-120b, qwen3.5, stable-diffusion-xl(免费), qwen3guard-8b(免费), nvidia-riva-tts(免费) | —<br>_$200 一次性（摊 1 月）_ ⏳ | $**200** | 注册建首个 Public Cloud project 激活试用 token | $200 免费额度 1 个月；需绑卡且限每法人一张；SDXL/Riva/Qwen3Guard 长期免费模型 | 长期有效 | ✅ [www.ovhcloud.com](https://www.ovhcloud.com/en/public-cloud/free-ai-api) | —（本会话未直接读到第三方源） |
| 16 | [Baseten](https://app.baseten.co) | 美国 · 平台型 | 试用金 | 无变化 | 🎁 试用金：$30 赠金｜模型：gpt-oss-120b, deepseek-v4-flash, glm-5.3-flash, kimi-k3 | —<br>_$30 一次性（摊 1 月）_ ⏳ | $**30** | 注册新 workspace 自动入账起赠 credits | 一次性起赠金；用尽且无支付方式则模型停用 | 长期有效 | ✅ [www.baseten.co](https://www.baseten.co/resources/changelog/usage-based-pricing-with-free-credits)<br>✅ [docs.baseten.co](https://docs.baseten.co/organization/billing) | —（本会话未直接读到第三方源） |
| 17 | [Exa AI](https://dashboard.exa.ai) | 美国 · 闭源 | 试用金 | 无变化 | 🎁 试用金：$20 赠金｜模型：exa-search, exa-deep-search, exa-answer, exa-agent | —<br>_$20 一次性（摊 1 月）_ ⏳ 🚫 | $**20** | 注册即得 $10；完成 onboarding 首个 team 再奖 $10 | Free Tier 每月 1 号重置 $10（持续性）；$20 为一次性合计；无需绑卡 | 长期有效 | ✅ [exa.ai](https://exa.ai/docs/reference/pricing) | —（本会话未直接读到第三方源） |
| 18 | [Nscale](https://console.nscale.com) | 英国 · 平台型 | 试用金 | 无变化 | 🎁 试用金：$5 赠金｜模型：llama-3.3-70b-instruct, qwen3-coder, deepseek-r1 | —<br>_$5 一次性（摊 1 月）_ ⏳ 🚫 | $**5** | console.nscale.com Google 登录后 Claim $5 free credit | 用完即止，未绑卡不可续 | 长期有效 | ✅ [www.nscale.com](https://www.nscale.com/blog/introducing-nscale-serverless-inference-scalable-ai-without-infrastructure-hassles) | —（本会话未直接读到第三方源） |
| 19 | [硅基流动 SiliconFlow](https://cloud.siliconflow.cn) | 中国 · 平台型 | 一次性赠送 | 无变化 | 💪 一次性赠送：¥18 券｜模型：Qwen 系列 / DeepSeek 蒸馏 / GLM 等国产开源全量 200+ 模型 | —<br>_¥18 ≈ $2.50 一次性_ ⏳ | $**2.5** | 手机号注册 + 注册送额度（当前口径：实名认证后送 ¥18 通用券） | 以人民币券结算；部分模型强制实名 | 长期有效 | ✅ [www.siliconflow.com](https://www.siliconflow.com/zh/pricing)<br>✅ [www.siliconflow.cn](https://www.siliconflow.cn/developer-talk/od7wj9rr23p95uhihmhrombp) | 📄 [www.beizigen.com](https://www.beizigen.com/post/siliconflow-invitation-code/)<br>📄 [zhuanlan.zhihu.com](https://zhuanlan.zhihu.com/p/712780071) |
| 20 | [MiniMax Open Platform 国内（platform.minimaxi.com）](https://platform.minimaxi.com/) | 中国 · 部分开源 · MiniMax-M3.1-Flash 42 | 试用金 | 无变化 | 🎁 试用金：¥15 券｜模型：MiniMax-M3, MiniMax-M3.1-Flash, Speech-2.8-HD | —<br>_¥15 ≈ $2.08 一次性_ ⏳ | $**2.08** | 注册并完成个人实名认证后发放赠金 | 注册赠金未在官方页面公示，15 元/约 90 天为两个独立第三方源交叉；2026-06-01 起改按 Token 计费，1000 积分=¥7 与刊例价 1:1、跨模态共享；与国际… | 长期有效 | ✅ [platform.minimaxi.com](https://platform.minimaxi.com/docs/guides/quickstart)<br>✅ [platform.minimax.cn](https://platform.minimax.cn/docs/pricing/overview) | 📄 [ai-bot.cn](https://ai-bot.cn/free-token-api/)<br>📄 [www.zingnex.cn](https://www.zingnex.cn/forum/thread/api-20) |
| 21 | [Moonshot Kimi Open Platform（国内，月之暗面）](https://platform.kimi.com/) | 中国 · 部分开源 · Kimi K3 44 | 一次性赠送 | 无变化 | 💪 一次性赠送：¥15 券｜模型：kimi-k3, kimi-k2.5, kimi-k2 | —<br>_¥15 ≈ $2.08 一次性_ ⏳ | $**2.08** | 国内手机号注册开放平台并实名，代金券自动发放抵扣 | 仅国内新用户实名发放；不可用于 Kimi K3（需充值解锁）；用尽自动停；与国际平台账号/计费完全独立 | 长期有效 | ✅ [www.kimi.com](https://www.kimi.com/help/kimi-api/api-free-trial)<br>✅ [platform.moonshot.cn](https://platform.moonshot.cn/docs/guide/account-and-payments) | —（本会话未直接读到第三方源） |
| 22 | [Fireworks AI](https://fireworks.ai) | 美国 · 平台型 | 试用金 | 无变化 | 🎁 试用金：$1 赠金｜模型：kimi-k3, glm-5.3, deepseek-v4.1-flash | —<br>_$1 一次性（摊 1 月）_ ⏳ | $**1** | Get Started 注册，新账户自动入账 $1 起始 credits | 无绑卡时全账户 10 RPM；$1 用完且未绑卡即停 | 长期有效 | ✅ [fireworks.ai](https://fireworks.ai/pricing)<br>✅ [docs.fireworks.ai](https://docs.fireworks.ai/faq-new/billing-pricing) | —（本会话未直接读到第三方源） |
| 23 | [Hyperbolic](https://app.hyperbolic.ai) | 美国 · 平台型 | 试用金 | 无变化 | 🎁 试用金：$1 赠金｜模型：meta-llama/Llama-3.3-70B, deepseek-v3, qwen3-235b | —<br>_$1 一次性（摊 1 月）_ ⏳ 🚫 | $**1** | 注册（Google/GitHub/邮箱）即获推理试用金 | Basic 免费层 60 RPM；$5+ 充值解锁 Pro 600 RPM | 长期有效 | ✅ [www.hyperbolic.xyz](https://www.hyperbolic.xyz/pricing) | —（本会话未直接读到第三方源） |
| 24 | [Xiaomi MiMo Open Platform (小米)](https://mimo.mi.com/) | 中国 · 开源 · MiMo-V2.6-Pro 46 | 一次性赠送 | 无变化 | 💪 一次性赠送：¥5 券｜模型：MiMo-V2.6, MiMo-V2.5-ASR, MiMo-V2.5-TTS | —<br>_¥5 ≈ $0.69 一次性_ ⏳ | $**0.69** | 注册并在个人中心完成首笔实名认证，¥5 赠金即时到账 | 赠金 40 天有效、仅抵扣 API 费用；受邀邀请双方各再得 ¥10 | 长期有效 | ✅ [mimo.mi.com](https://mimo.mi.com/docs/zh-CN/quick-start/promotions/new%20user) | —（本会话未直接读到第三方源） |
| 25 | [Novita AI](https://novita.ai) | 美国 · 平台型 | 试用金 | 无变化 | 🎁 试用金：$0.5 赠金｜模型：deepseek-v4-flash, llama-3.1-8b-instruct, qwen2.5-7b-instruct, glm-4-9b-0414 | —<br>_$0.5 一次性（摊 12 月）_ ⏳ | $**0.5** | 注册即得小额 voucher | 注册 voucher 金额官方未公布（第三方口径 ~$0.5/1年）；referral 双向各 $10 | 长期有效 | ✅ [docs.novita.ai](https://docs.novita.ai/guides/sandbox-pricing) | —（本会话未直接读到第三方源） |
| 26 | [Z.ai（智谱国际平台 api.z.ai）](https://z.ai) | 中国 · 部分开源 · GLM-5.3 45 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：GLM-5.3/5.2/4.7 全系, GLM-4.7-Flash / 4.5-Flash（$0 免费模型） | — ⏳ | — | z.ai 邮箱或 Google 注册 → Dashboard 取 API Key，美元计价 | 官方定价页列出 GLM-4.7-Flash / 4.5-Flash 等 $0 免费模型（长期）；新用户前 5 天有每日自动发放的旗舰体验额度（官方 ZCode 欢迎页口径，限时 … | 长期有效 | ✅ [zcode.z.ai](https://zcode.z.ai/en/docs/configuration)<br>✅ [docs.z.ai](https://docs.z.ai/guides/overview/pricing) | 📄 [www.layer3labs.io](https://www.layer3labs.io/guides/z-ai-pricing)<br>📄 [00011000.com](https://00011000.com/tools/zhipu-ai) |
| 27 | [腾讯云 TokenHub（国内，原混元 API 入口）](https://cloud.tencent.com/product/tokenhub) | 中国 · 开源 | 一次性赠送 | 无变化 | 💪 一次性赠送：注册赠 1,000,000 tokens｜模型：hy3 全系语言模型, 多模态理解/图像/视频/3D, 第三方 DeepSeek 等 | — ⏳ | — | 腾讯云主账号 → 首次激活 TokenHub 自动领新人免费体验包 | 旧混元平台模型（hunyuan-lite/turbos/t1）2026-06-22 下线、平台 2026-09-30 停服，『hunyuan-lite 永久免费』已成历史；领取双… | 2026-12-31（剩 4 天 ⏰） | ✅ [cloud.tencent.com](https://cloud.tencent.com/document/product/1823/130053)<br>✅ [cloud.tencent.com](https://cloud.tencent.com/document/product/1823/130079)<br>✅ [main.qcloudimg.com](https://main.qcloudimg.com/raw/document/product/pdf/1823_131381_cn.pdf) | 📄 [github.com](https://github.com/peter123023/awesome-free-llm-api) |
| 28 | [Qoder（阿里，国际版 AI IDE）](https://qoder.com) | 中国 · 闭源 | 签到积分 | 无变化 | ✅ 签到积分：签到 100 点/日 + 注册赠 300 点｜模型：基础模型池（免费档）, Qwen 系列, SOTA 模型（活动期轮换） | — ⏳ | — | 官网下载桌面端（国际版）→ 邮箱验证码注册；体验版即可参与每日领取活动 | 每日 100 Credits 为限时活动（2026-09-18 起、结束日待公告）：需当天 10:00～次日 10:00 窗口在桌面端**手动领取**、不滚存；每笔自领取起 30… | 长期有效 | ✅ [docs.qoder.com](https://docs.qoder.com/zh/events/100credits)<br>✅ [docs.qoder.com](https://docs.qoder.com/zh/account/pricing)<br>✅ [docs.qoder.com](https://docs.qoder.com/zh/events/sotafree)<br>✅ [forum.qoder.com](https://forum.qoder.com/t/qoder/6368) | 📄 [www.163.com](https://www.163.com/dy/article/L76S0E0F05566SCS.html) |
| 29 | [Qoder CN（阿里，中国大陆版，原通义灵码）](https://qoder.com.cn) | 中国 · 闭源 | 签到积分 | 无变化 | ✅ 签到积分：签到 100 点/日 + 注册赠 300 点｜模型：Qwen / GLM / DeepSeek / Kimi / MiniMax 国产模型池（国内部署） | — ⏳ | — | qoder.com.cn 注册（手机号，未注册阿里云会自动建号）→ 下载 Desktop/JetBrains 插件 | 每日 100 Credits 为限时活动（2026-09-18 起、结束日待公告）：需当天 10:00～次日 10:00 窗口在桌面端**手动领取**、不滚存；每笔 30 天有效… | 长期有效 | ✅ [help.aliyun.com](https://help.aliyun.com/zh/lingma/billing-description)<br>✅ [docs.qoder.cn](https://docs.qoder.cn/getting-started/individual-edition-quick-start)<br>✅ [docs.qoder.cn](https://docs.qoder.cn/product-overview/account-and-subscription) | 📄 [developer.aliyun.com](https://developer.aliyun.com/article/1768159/)<br>📄 [developer.aliyun.com](https://developer.aliyun.com/article/1767077) |
| 30 | [Trae（字节，AI IDE 国际版）](https://www.trae.ai) | 中国 · 闭源 | 免费层 | 无变化 | 🆓 免费层：5,000 请求/日｜模型：Claude / GPT / Gemini / DeepSeek 池（Auto 模式路由） | — ⏳ | — | GitHub/Google/邮箱注册 IDE 即用，无需信用卡 | Free 仅 Auto 模式 + 普通队列（高峰排队）+ 无 SOLO + 云任务并行 2；Dollar Usage 官方 2026-10 起不再公布具体数额（仅『有限额度/月』… | 长期有效 | ✅ [www.trae.ai](https://www.trae.ai/pricing)<br>✅ [www.trae.ai](https://www.trae.ai/blog/trae_membership_0213)<br>✅ [docs.trae.ai](https://docs.trae.ai/ide/new-plans-and-billing) | 📄 [global.v2ex.co](https://global.v2ex.co/t/1192644)<br>📄 [developer.volcengine.com](https://developer.volcengine.com/articles/7610263049119186953) |
| 31 | [火山引擎豆包大模型（国内方舟）](https://www.volcengine.com/product/doubao) | 中国 · 闭源 | 一次性赠送 | 🚫 新增死链 1 条 | 💪 一次性赠送：注册赠 500,000 tokens｜模型：doubao-seed 全线（除多模态向量化/同声传译） | — ⏳ 🚫 | — | 手机号注册 → 控制台开通模型服务；未开通账号自动适用『安心体验模式』 | 安心体验赠送为开通模型服务后**自动到账**、非每日；安心体验模式本身是默认关闭的可选保护开关（仅耗免费额度、用尽即停、关闭不可重开）；图像模型约 200 张、视频约 200 万… | 长期有效 | ✅ [www.volcengine.com](https://www.volcengine.com/docs/82379/1465347) | 📄 [blog.csdn.net](https://blog.csdn.net/AdamsLi/article/details/167995046) |
| 32 | [BytePlus ModelArk（字节国际版方舟）](https://www.byteplus.com/en/product/modelark) | 中国 · 闭源 | 一次性赠送 | 无变化 | 💪 一次性赠送：注册赠 500,000 tokens｜模型：Dola Seed 系（豆包国际名）, Dola Seedream 生图, SkyLark, DeepSeek/Kimi 第三方 | — ⏳ | — | console.byteplus.com 邮箱+密码+邮箱验证注册，即取 API Key | 支持 Free Tokens Only 模式（额度用尽即停）；首 10 亿 token 5 折促销已于 2025-12-31 结束；与国内方舟账号额度不互通、模型命名不同 | 长期有效 | ✅ [docs.byteplus.com](https://docs.byteplus.com/zh-CN/docs/ModelArk/promotion)<br>✅ [www.byteplus.com](https://www.byteplus.com/zh-CN/topic/512889) | 📄 [github.com](https://github.com/diegosouzapw/OmniRoute/blob/main/docs/reference/FREE_TIERS.md) |
| 33 | [OpenRouter](https://openrouter.ai) | 美国 · 平台型 | 免费层 | 无变化 | 🆓 免费层：50 请求/日｜模型：19+ 个 :free 后缀文本模型(含 deepseek/qwen/llama 等) + openrouter/free 路由 | — ⏳ | — | 邮箱注册即取 API Key；无需信用卡 | :free 模型 20 RPM / 50 RPD；充值满 $10（历史累计）解锁 1000 RPD；按请求计不限 tokens | 长期有效 | ✅ [openrouter.ai](https://openrouter.ai/docs/api_reference/limits)<br>✅ [openrouter.ai](https://openrouter.ai/pricing)<br>✅ [openrouter.ai](https://openrouter.ai/docs/faq) | —（本会话未直接读到第三方源） |
| 34 | [Google AI Studio / Gemini API](https://aistudio.google.com) | 美国 · 闭源 · Gemini 4 Argon 53 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：gemini-3.8-flash, gemini-3.6-flash, gemini-2.5 系列(免费层口径官方动态调整) | — ⏳ | — | Google 账号登录 AI Studio → Get API key；免费层无需绑卡 | 免费层 RPM 不断下调中（高峰会 429）；部分高级模型(Pro/图像)免费层不可用 | 长期有效 | ✅ [ai.google.dev](https://ai.google.dev/gemini-api/docs/rate-limits)<br>✅ [ai.google.dev](https://ai.google.dev/gemini-api/docs/pricing) | —（本会话未直接读到第三方源） |
| 35 | [Tencent Cloud TokenHub（国际站）](https://www.tencentcloud.com/product/tokenhub) | 中国 · 开源 | 一次性赠送 | 无变化 | 💪 一次性赠送：注册赠 1,000,000 tokens｜模型：hy3 语言模型 + 第三方模型（国际池） | — ⏳ | — | 国际站主账号首次激活 TokenHub 领 New User Free Trial Package | 每领取一个资源包自动冻结 $1（可退）；领取双通道：模型广场手动勾选 或 首次调用自动领；无每日签到机制；与国内站额度/账号独立 | 2026-12-31（剩 4 天 ⏰） | ✅ [intl.cloud.tencent.com](https://intl.cloud.tencent.com/document/product/1300/80423)<br>✅ [www.tencentcloud.com](https://www.tencentcloud.com/techpedia/144120) | —（本会话未直接读到第三方源） |
| 36 | [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) | 美国 · 平台型 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：Llama 3.x / Qwen2.5 / Mistral 7B / SDXL 图像等 | — ⏳ | — | Cloudflare 账号 → Workers AI 直接绑定，或 REST API | 按 neuron 计费；免费 10,000 neurons/天（tokens 数随模型而定） | 长期有效 | ✅ [developers.cloudflare.com](https://developers.cloudflare.com/workers-ai/platform/pricing/) | —（本会话未直接读到第三方源） |
| 37 | [阿里云百炼 DashScope](https://bailian.console.aliyun.com) | 中国 · 开源 · Qwen3.8-Max-0902 45.4 | 一次性赠送 | 无变化 | 💪 一次性赠送：一次性赠送｜模型：qwen 系列（各模型免费额度不同） | — ⏳ | — ⚠️ | 阿里云账号开通百炼 → 新用户按模型层获得免费试用额度（qwen-turbo 等百万级 tokens；时有时效） | 额度有有效期；具体以控制台展示为准 | 长期有效 | ✅ [help.aliyun.com](https://help.aliyun.com/zh/model-studio/getting-started/models) | —（本会话未直接读到第三方源） |
| 38 | [Hugging Face Inference Providers](https://huggingface.co/docs/inference-providers) | 美国 · 平台型 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：hf 推理路由全模型（groq/together 等多家后端） | — ⏳ | — ⚠️ | HF 账号自带少量月度 free credits（登录即有）；PRO 账号额度更高 | 免费账户 credits 量极小，主要用于试玩；具体钱数官方动态调整 | 长期有效 | ✅ [huggingface.co](https://huggingface.co/docs/inference-providers)<br>✅ [huggingface.co](https://huggingface.co/docs/inference-providers/pricing) | —（本会话未直接读到第三方源） |
| 39 | [Gemini CLI（终端 agent 客户端）](https://github.com/google-gemini/gemini-cli) | 美国 · 闭源 · Gemini 4 Argon 53 | 免费层 | 无变化 | 🆓 免费层：250 请求/日｜模型：gemini-3.8-flash, gemini-3.6-flash（免费层可用阵容动态调整） | — ⏳ | — | Google 账号登录即可，免费层无需绑卡 | 免费层限速较低（高峰 429）；模型阵容与限额动态调整；与 AI Studio 免费层共享池 | 长期有效 | ✅ [ai.google.dev](https://ai.google.dev/gemini-api/docs/rate-limits) | —（本会话未直接读到第三方源） |
| 40 | [Qwen Code CLI（终端 agent 客户端）](https://github.com/QwenLM/qwen-code) | 中国 · 开源 · Qwen3.8-Max-0902 45.4 | 免费层 | 无变化 | 🆓 免费层：2,000 请求/日｜模型：qwen3-coder 系列（OAuth 免费池） | — ⏳ | — | npm 装 @qwen-code/qwen-code → 启动选 qwen-oauth 设备码登录，无需绑卡 | OAuth 免费池限额以官方 docs 实时口径为准；付费 DashScope Key 可再解锁 | 长期有效 | ✅ [qwenlm.github.io](https://qwenlm.github.io/qwen-code-docs/en/users/configuration/auth/)<br>✅ [github.com](https://github.com/QwenLM/qwen-code) | —（本会话未直接读到第三方源） |
| 41 | [GitHub Copilot Free（IDE/网页 agent 客户端）](https://github.com/features/copilot) | 美国 · 闭源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：官方指定的有限模型池（免费层阵容由 GitHub 单方面调整） | — ⏳ | — | GitHub 账号一键开通；认证学生可白嫖 Copilot Student | limited access：补全 + 有限聊天/配额；企业账号禁用；详细数字以 plans 页为准 | 长期有效 | ✅ [docs.github.com](https://docs.github.com/en/copilot/get-started/plans) | —（本会话未直接读到第三方源） |
| 42 | [OpenCode Zen（agent 客户端模型网关）](https://opencode.ai/zen) | 美国 · 平台型 | 其他（非免费） | 无变化 | ℹ️ 其他（非免费）：其他（非免费）｜模型：GLM/Kimi/Qwen 等精选池（官方统一基准测试） | — ⏳ | — | opencode 客户端配 Zen endpoint，$20 起充 | 无免费层、无注册赠送；卖点为『零加成单价 + 挑过模型的网关』，与 OpenRouter :free 组合可白嫖 | 长期有效 | ✅ [opencode.ai](https://opencode.ai/zen) | —（本会话未直接读到第三方源） |
| 43 | [Kilo Code（IDE/CLI agent 客户端）](https://kilocode.ai) | 美国 · 开源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：500+ 模型零加成；免费模型池（Auto Free 自动路由） | — ⏳ | — | GitHub/邮箱注册 app.kilo.ai → 装 VS Code 插件或 CLI | 免费池额度与模型动态调整；限时活动以站内公告为准；企业版有 Cursor 迁移优惠（非白嫖主线） | 长期有效 | ✅ [kilocode.ai](https://kilocode.ai)<br>✅ [kilocode.ai](https://kilocode.ai/pricing) | —（本会话未直接读到第三方源） |
| 44 | [StepFun (阶跃星辰)](https://platform.stepfun.com/) | 中国 · 开源 · Step 5 Preview 44 | 限时活动 | 🚫 新增死链 1 条 | ⏳ 限时活动：限时活动｜模型：stepaudio-3-chat-preview, stepaudio-3-realtime-preview, stepaudio-3-music-preview | — ⏳ 🚫 | — | 注册即可申请 API Key | 仅 stepaudio-3 系列 preview 模型标『限时免费』，随时可移出；text 模型无免费层 | 长期有效 | ✅ [platform.stepfun.com](https://platform.stepfun.com/docs/zh/guides/pricing/details) | —（本会话未直接读到第三方源） |
| 45 | [Kimi Platform（国际，platform.kimi.ai）](https://platform.kimi.ai/) | 中国 · 部分开源 · Kimi K3 44 | 限时活动 | 无变化 | ⏳ 限时活动：限时活动｜模型：kimi-k3(1M 上下文), k2.7-code, k2.6/k2.5 | — ⏳ | — | 邮箱或 Google 注册，美元计价；API 端点 api.moonshot.ai/v1 | 无新用户免费层：须先充值最低 $1 才激活 API 调用；累计充值满 $5 送 $5 代金券（条件赠金，不折算为免费额度）；累计 $10 进 Tier 1、最高 Tier 5=$… | 长期有效 | — | 📄 [view.inews.qq.com](https://view.inews.qq.com/a/20260421A02TS600)<br>📄 [geotoolbox.ai](https://geotoolbox.ai/blog/kimi-api-pricing)<br>📄 [www.iqilian.com](https://www.iqilian.com/learn/kimi-api-jifei/) |
| 46 | [SenseTime SenseNova (商汤日日新)](https://token.sensenova.cn/) | 中国 · 部分开源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：sensenova-u1.5-lite, sensenova-6.7-flash-lite | — ⏳ 🚫 | — | Token Plan 页免费开始并申请 API Key | 公测期免费：每 5 小时 1500 次请求，模型独立计数；公测截止未公示 | 长期有效 | ✅ [www.sensetime.com](https://www.sensetime.com/cn/news/sensenova-u1-5-lite-token-plan-20260911-1741) | —（本会话未直接读到第三方源） |
| 47 | [Baidu Comate (文心快码)](https://comate.baidu.com/) | 中国 · 闭源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：comate(文心内置) | — ⏳ | — | 安装 VSCode/JetBrains 插件并登录 | 个人标准版免费；专业/企业版按人头收费 | 长期有效 | ✅ [comate.baidu.com](https://comate.baidu.com/zh/page/un1ao36mvok) | —（本会话未直接读到第三方源） |
| 48 | [Fitten Code (非十科技)](https://code.fittentech.com/) | 中国 · 闭源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：fittencode(自研代码模型) | — ⏳ | — | 官网注册免费账户，装 VSCode/JetBrains 插件即用 | Individual 档 Free；部分 Pro 能力『限时免费』；无 API 出口 | 长期有效 | ✅ [code.fittentech.com](https://code.fittentech.com/) | —（本会话未直接读到第三方源） |
| 49 | [Zhipu CodeGeeX (智谱)](https://codegeex.cn/) | 中国 · 开源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：codegeex-4(基于 GLM 自研) | — ⏳ | — | 官网下载插件注册即用 | 个人用户免费；插件型无 API 赠金语义（不与 zhipu-bigmodel 重复计） | 长期有效 | ✅ [codegeex.cn](https://codegeex.cn/) | —（本会话未直接读到第三方源） |
| 50 | [NVIDIA NIM](https://build.nvidia.com) | 美国 · 开源 · Nemotron 3.5 Super VL 26 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：nvidia/nemotron-3-ultra-550b-a55b, deepseek-ai/deepseek-v4, qwen/qwen3-coder | — ⏳ | — | build.nvidia.com 注册后 Dashboard 生成 API key | 免费原型层按限速运行（多数模型 40 RPM），不按 token 计费 | 长期有效 | ✅ [build.nvidia.com](https://build.nvidia.com/en-us) | —（本会话未直接读到第三方源） |
| 51 | [Cohere](https://dashboard.cohere.com) | 加拿大 · 部分开源 · Command A+ 37 | 免费层 | 无变化 | 🆓 免费层：33 请求/日｜模型：command-a-plus, command-a, command-a-reasoning, command-r7b, embed-4, rerank-3.5 | — ⏳ | — | 注册即自动创建 Trial key | 1000 API calls/月（全端点合计）；Chat 20 RPM / Rerank 10 RPM；禁商用 | 长期有效 | ✅ [docs.cohere.com](https://docs.cohere.com/docs/rate-limits) | —（本会话未直接读到第三方源） |
| 52 | [Perplexity](https://www.perplexity.ai) | 美国 · 闭源 | 免费层 | 无变化 | 🆓 免费层：3 请求/日｜模型：perplexity-web-pro-search, sonar | — ⏳ 🔒 | — | 邮箱/Google 注册即享免费层 | 免费层约 3-5 次 Pro Search/天 + 1 次深度研究/月；API 侧无免费积分 | 长期有效 | ✅ [docs.perplexity.ai](https://docs.perplexity.ai/getting-started/pricing) | —（本会话未直接读到第三方源） |
| 53 | [Poe (Quora)](https://poe.com) | 美国 · 平台型 | 签到积分 | 无变化 | ✅ 签到积分：签到 约300 点/日｜模型：poe-bot-claude, poe-bot-gpt, poe-bot-gemini, poe-bot-grok | — ⏳ 🔒 | — ⚠️ | 注册免费账户自动每日发放 points | 每日 points 24h 重置不结转；不可用于前沿模型；官方不公布具体点数 | 长期有效 | ✅ [help.poe.com](https://help.poe.com/hc/en-us/articles/19944206309524-Poe-FAQs) | —（本会话未直接读到第三方源） |
| 54 | [Cursor](https://cursor.com) | 美国 · 闭源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：composer, tab (completion), agent (受限) | — ⏳ | — | 下载安装器+注册，无需信用卡入 Hobby 免费层 | Agent/Tab 有配额限制但官方从未公布具体数字；高峰 slow_queue 延迟 | 长期有效 | ✅ [cursor.com](https://cursor.com/pricing) | —（本会话未直接读到第三方源） |
| 55 | [Windsurf (Devin Desktop)](https://windsurf.com) | 美国 · 闭源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：swe-1.x, tab (completion), cascade-agent (受限) | — ⏳ | — | windsurf.com/pricing 选 Free | Free 档 daily/weekly token 配额，官方未公布具体数值 | 长期有效 | ✅ [windsurf.com](https://windsurf.com/pricing) | —（本会话未直接读到第三方源） |
| 56 | [xAI Grok](https://grok.com) | 美国 · 部分开源 · Grok 4.7 46 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：grok-4.7-fast | — ⏳ | — | X 或 grok.com 登录免费账户即享 Limited 使用 | free tier Limited（Chat+图像+Build）；具体数字官方未公布；无 API | 长期有效 | ✅ [x.ai](https://x.ai/pricing) | —（本会话未直接读到第三方源） |
| 57 | [Google Gemini Code Assist (individuals)](https://developers.google.com/gemini-code-assist) | 美国 · 闭源 · Gemini 4 Argon 53 | 免费层 | 无变化 | 🆓 免费层：6,000 请求/日｜模型：gemini-code-assist(auto), gemini-cli(合并额度) | — ⏳ | — | Google 账号登录装 IDE 插件即可，无信用卡 | 代码请求 6000/天 + 聊天 240/天；Agent/Gemini CLI 共享上限 | 长期有效 | ✅ [developers.google.com](https://developers.google.com/gemini-code-assist) | —（本会话未直接读到第三方源） |
| 58 | [MiniMax Code (international)](https://agent.minimax.io) | 中国 · 部分开源 · MiniMax-M3.1-Flash 42 | 签到积分 | 无变化 | ✅ 签到积分：签到 400 点/日 + 4,000 点/周｜模型：minimax-m3, minimax-m3.1-flash | — ⏳ | — | 注册后每日完成 check-in 赚积分 | check-in 400 点/天，第 4/7 天各 1000 点/天，满周共 4000；积分 30 天有效；限于 MiniMax Code 客户端 | 长期有效 | ✅ [agent.minimax.io](https://agent.minimax.io/docs/code/account/usage) | —（本会话未直接读到第三方源） |
| 59 | [ZCode（智谱 GLM Coding，Z.ai 官方 CLI）](https://zcode.z.ai) | 中国 · 部分开源 · GLM-5.3 45 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：glm-5.3, glm-5.3-flash, glm-5.2 | — ⏳ | — | Z.ai 账号登录 ZCode 客户端，自动获得免费 Start Plan | 免费 Start Plan 为 ZCode 客户端内置档位，额度/限速未在官方页面公示具体数字；仅限 ZCode CLI 使用；付费走 Z.ai GLM Coding Plan … | 长期有效 | ✅ [zcode.z.ai](https://zcode.z.ai/en/docs/configuration) | —（本会话未直接读到第三方源） |
| 60 | [千问办公 QwenWork（阿里）](https://qwenwork.alibaba.com) | 中国 · 闭源 | 免费层 | 无变化 | 🆓 免费层：限速免费（量级未公布）｜模型：qwen3.8, qwen3.7-plus | — ⏳ 🚫 | — ⚠️ | 阿里云账号登录千问办公公有云版即用免费档 | 公有云版免费档额度官方未公示；企业旗舰版需企业自有域名部署；仅限千问办公产品内使用，无公开 API 出口 | 长期有效 | ✅ [qwenwork.alibaba.com](https://qwenwork.alibaba.com) | —（本会话未直接读到第三方源） |
> 表内 60 条合计：持续 ≈ **$231/月** · 一次性 ≈ **$365**
<!-- AUTO-TABLE-END -->

## 免费内容怎么读

价值已**拆成两栏**，避免"一次性薅 5000 积分"和"天天能领"混在一个数字里：

- **持续价值（USD/月）**：政策存活期内可重复薅的部分——免费层日额度（日额度×30 折算）、每日签到积分、每月邀请返利、活动日领 credits。用厂商付费价（`est_usd_per_mtok` 或 `point_value_usd`）折算。
- **一次性价值（USD）**：只到账一次的部分——注册赠金/积分/tokens、试用金、人民币券。展示原始金额（有摊销说明写注）。
- **较昨日**：与昨日快照（`data/scan-state.json`）对比，持续/一次性价值、额度数字、类型、模型池、到期日、链接体检有变动时逐条列出（`旧→新`），无变动显示「无变化」，首次收录显示「🆕 新增」。
- **免费层（Rate-limited free tier）**：永久免费但限速（RPM/TPD/TPM），适合原型和小项目。
- **签到积分（Check-in）**：每日打卡送积分或 tokens（例如腾讯 WorkBuddy「月包 500 积分 + 签到/日」，以官方加量包价 1 积分=$0.03 锚定折算）。
- **限时活动（Promo）**：有明确 deadline 的活动，过期前排最前。
- 标 `—` 表示不限量限速型（价值取决于你的调用密度），标 `⚠️` 表示信源待核或数据陈旧，🔒 表示需登录页（非死链）。
- **官方验证 / 第三方验证两列**：按 `data/sources.yml` 如实列举本仓库**真实读到过**的信源（官方 docs/活动页 vs 独立媒体/社区），两列都不空 = 双源交叉印证；缺一边即为单源，两边都没有的条目排表尾并标 ⚠️。没核实过的页面不会进列——宁缺毋滥。

## 数据字段（PR 模板见 CONTRIBUTING.md）

| 字段 | 说明 |
|---|---|
| `provider / website / docs` | 厂商名、控制台入口、限额文档 |
| `offer.type` | 免费层 / 试用金 / 签到积分 / 一次性赠送 / 限时活动 |
| `offer.models` | 覆盖模型 |
| `offer.requests_day / tokens_day / tokens_month` | 量级上限 |
| `offer.points_daily / points_monthly / credits_day` | 签到与日领机制（`credits_day` 视同签到积分；签到条目一律显式写出每日积分） |
| `offer.points_weekly / daily_points_unofficial` | 周口径实际积分（如第 4/7 天翻倍）；非官方公布的每日积分标注「约」 |
| `offer.credits_usd / credits_cny / valid_months` | 一次性金额与摊销 |
| `offer.signup_tokens / signup_points` | 注册赠送 |
| `point_value_usd / est_usd_per_mtok` | 折算价格锚 |
| `value_override_recurring_usd / value_override_once_usd` | 人工指定某侧价值 |
| `restrictions` | 限制条件（并发/商用/实名/网络） |
| `signup` | 注册方法和手段 |
| `verified / confidence` | 最后人工核查日 + 信号强度 |

## 🍋 检索中有意思的发现（人工精选，随扫描更新）

- **WorkBuddy 的积分有官方价格锚**：免费版每月 500 积分 + 每日签到，而官方加量包是 **500 积分 = $15**——即 1 积分 $0.03，折算下来白嫖层月价值超 $100（含签到）。模型池含 Kimi-K3、GLM-5.3、DeepSeek-V4.1-Flash，Hy4 限时免费。社区已有人做了**自动签到脚本**（`88lin/workbuddy-auto-signin`，行动前先读它是否违反服务条款）。
- **Qoder（阿里国际版）天天有面包屑**：免费用户**每日桌面端领 100 通用 Credits**（2026-09-18 起长期活动），当天不领不累计；另有轮换的 SOTA 模型限时活动。CN 版（原灵码）社区版免费、Pro ¥59/月。
- **Qwen Code CLI 是其余 agent 客户端里最慷慨的**：`qwen-oauth` 免费池长期给 **2000 请求/天上限级别**的额度（Gemini CLI 只给 250/日），白嫖终端 agent 首选 Qwen。
- **OpenRouter 的隐藏加速器**：`:free` 模型默认 50 请求/天，但**历史累计充值满 $10（不要求消耗）就永久升到 1000 请求/天**——充 $10 相当于买了张长期饭票。
- **Cerebras 是政策多变教材**：2026-07-21 把“每日 100 万 tokens 永久免费”改成了 **$5 一次性试用金**。这类“免费层随时变试用金”是常态，盯 `verified` 日期比盯排名第一更靠谱。
- **智谱的邀请制经济学**：GLM-4.x-Flash 系**永久免费（并发 1）**已是大礼，但更狠的是邀请制——**每月最多邀 10 个新用户 = 每月最高 2 亿免费 tokens**，按付费价折算约 $22/月。
- **Google 除 Flash 免费外还有暗器**：**Google Search grounding 每月 5000 次免费**（带实时搜索的 RAG），做小时效敏感应用比纯模型免费值钱。
- **Groq 送了个免费的 agentic 模型**：`groq/compound`（会自己调工具的混合模型）在免费层也有 250 请求/天，做 agent demo 零成本。
- **活动下线史值得收藏**：硅基流动“注册送 2000 万 tokens”早已下线，改为实名送 ¥18 通用券；此类“羊毛速朽”提醒我们：看到粥要趁热。

## 自动扫描机制（每日 10:00 北京时间扫描，每周五发周报邮件）

1. `data/offers.yml` 里的每条记录，机器人每天会：
   - **探活**：访问 `website` 和 `docs` 链接，404/超时的条目会被打上 🚫 标记并开 issue；
   - **新鲜度**：`verified` 超过 45 天未人工复核的条目会标 ⚠️；
   - **折算**：拆分「持续 vs 一次性」两部分价值重新排序，同步重建**中英双语 README**（`README.md` / `README_EN.md`）+ `reports/` 快照 + **每周五邮件**（HTML 正文 + md 附件，Secrets 缺失时自动跳过发送）；英文长文本单元格由 `src/i18n.py` 按条目维护，缺失时回落中文。
2. 数据任何人工变更都会在 git diff 里留下审计痕迹。

## 📮 订阅邮件（周自动送达）

不想自己跑机器人？**在 [Issues](https://github.com/yanqingwang/free-ai-credits/issues/new/choose) 选「📮 订阅 / 退订邮件」模板**，填邮箱提 issue，机器自动加密入档并回复确认：

- **每周五**（10:00 北京时间）收到整理好的《免费额度周报》，不做每日推送；
- 邮箱以 **AES-256 加密后**（`data/subscribers.enc`）随仓库公开——密文向爬虫不透明，维护者也**读不出明文**，发送时才由工作流解密；
- **表单环节**：机器人会在处理完的**几十秒内**自动把 issue 标题/正文脱敏（改为"已加密入档"），明文不长期留在公开页面；仓库 watcher 的实时通知邮件会包含原文（当前 watcher 实际上只有维护者一个人）；
- 退订：随时再开一个同样的 issue 把「动作」切到退订；
- 没有二次点击确认机制（无后端限制）；若有人冒名订阅了你的邮箱，邮件尾部有退订指引，也可提 issue 请维护者删除。

## ⚠️ 免责声明

- 一切以**各厂商控制台/定价页为准**，本仓库数据为参考快照，可能滞后 1 周以上；
- 免费额度政策变动频繁（Groq 2026-09 阵容精简、Cerebras 2026-07 取消永久免费层），请以 `verified` 日期自行判断新旧；
- 本仓库与任何厂商无利益关系，排名不含返利链接。

## Roadmap
- [ ] 各厂商页面自动 diff（不只探活，抓正文变化提醒）
- [ ] 每周 issue 自动 @ 上一期挂掉条目的提交者复核
- [ ] 接入社区提交模板（表单式）
