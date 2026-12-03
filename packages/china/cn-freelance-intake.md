---
name: cn-freelance-intake
description: ALWAYS USE THIS SKILL when a user asks for help with Chinese tax compliance AND mentions freelancing, self-employment, software developer, contractor, individual industrial commercial household (个体工商户), limited liability company (有限公司), or WFOE in China. Trigger phrases (mixed Chinese + English) "中国个税年度汇算", "中国 SME 税务", "上海公司报税", "深圳 freelancer 税务", "WFOE 报税", "金税四期 合规", "个体工商户经营所得", "China tax filing", "China freelance tax", "China comprehensive income annual reconciliation", "WFOE annual return". REQUIRED entry point — downstream cn-iit, cn-corporate-tax, china-vat, cn-fapiao-einvoice, cn-social-insurance, cn-withholding, cn-stamp-tax, cn-formation, cn-return-assembly. ALWAYS-read closer in Chinese 在开始任何中国税务工作流前必须先阅读本技能.
jurisdiction: CN
category: orchestrator
tax_year: 2026
version: 1.1
last_updated: 2026-12-02
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# CN Freelance Intake

## 中国大陆自由职业者与中小企业税务承接

整理自然人、个体工商户、个人独资企业、合伙企业、公司及外商投资企业的申报资料。先确定纳税年度、登记主体和交易事实，再为各项业务选择下游技能。下表和日期以 2026 年适用规则为基准。早期所属期须另外核对当时有效的规定。

## 居民身份与所得分类

- **居民个人。** 自 2019 年 1 月 1 日起，在中国境内有住所，或无住所但在一个纳税年度内在境内累计满 183 天的个人，属于居民个人。住所按户籍、家庭和经济利益关系所形成的习惯性居住判断。无住所个人在境内停留当天满 24 小时的计入居住天数。 [个人所得税法第一条](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm) · [个人所得税法实施条例第二条](https://www.chinatax.gov.cn/n810219/n810744/n3752930/n3752974/c3963364/content.html) · [财政部、税务总局公告 2019 年第 34 号](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5202334/content.html)。
- **无住所个人的境外所得。** 2019 年起适用的规则要求核对当前纳税年度及此前连续 6 个年度。当前在境内居住累计满 183 天且此前任一年度不足 183 天或有单次离境超过 30 天的，来源于境外且由境外单位或个人支付的所得适用有关免税和备案规则。核对实际行程、收入来源、支付人和协定事实。 [个人所得税法实施条例第四条](https://www.chinatax.gov.cn/n810219/n810744/n3752930/n3752974/c3963364/content.html) · [财政部、税务总局公告 2019 年第 34 号](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5202334/content.html)。
- **劳务报酬和经营所得。** 自 2019 年起，居民个人的劳务报酬属于综合所得，个体工商户经营所得及其他符合定义的经营所得按经营所得规则计算。技术服务或咨询的名称本身不足以区分两者。核对合同、经营方式、登记主体、工作关系和实际履约，再进入 `cn-iit`。 [个人所得税法第二条及第六条](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm) · [个人所得税法实施条例第六条](https://www.chinatax.gov.cn/n810219/n810744/n3752930/n3752974/c3963364/content.html)。
- **综合所得年度汇算。** 居民个人需要办理年度汇算的，通常在次年 3 月 1 日至 6 月 30 日办理。适用税务总局令第 57 号的，应核对是否需要汇算、专项附加扣除及已扣缴税额。2026 年所属期的普通年度汇算窗口为 2027 年 3 月 1 日至 6 月 30 日。 [个人所得税法第十一条](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm) · [税务总局令第 57 号第五至七条](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202502/t475327.html)。
- **外籍居民个人的年度选择。** 对符合居民个人条件的外籍个人，核对本纳税年度已选择专项附加扣除，还是按规定享受住房补贴、语言训练费、子女教育费等津补贴免税优惠。两者不得同时享受，选定后在同一纳税年度内不得变更。该政策执行至 2027 年 12 月 31 日。收集选择记录、雇佣安排、费用凭证和扣缴明细，交由 `cn-iit` 按具体项目核对资格并与年度汇算衔接。 [财政部、税务总局公告 2023 年第 29 号第一、二条](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5211526/content.html)。
- **经营所得申报。** 适用经营所得个人所得税的，在月度或季度终了后 15 日内预缴，次年 3 月 31 日前办理汇算清缴。2026 年经营所得的普通年度期限为 2027 年 3 月 31 日。核对主管税务机关确定的期间和适用调整。 [个人所得税法第十二条](https://jdjc.mof.gov.cn/fgzd/202201/t20220118_3783067.htm)。

## 主体、增值税和发票

- **公司及外资登记。** 普通公司依 2024 年 7 月 1 日起施行的公司法区分公司与股东。外商投资项目按 2024 年 11 月 1 日起施行的全国外资准入特别管理措施及实际经营活动核对限制。登记与股权问题进入 `cn-formation`，公司所得税进入 `cn-corporate-tax`。 [公司法第三条、第四条及第三十三条](https://www.samr.gov.cn/xyjgs/flfg/art/2024/art_d4e84936a8a744f8928ac7aec7594345.html) · [2024 年全国外商投资准入负面清单](https://www.ndrc.gov.cn/xxgk/zcfb/fzggwl/202409/t20240907_1392875.html)。
- **增值税登记分类。** 2026 年 1 月 1 日起，小规模纳税人的法定标准为年应征增值税销售额不超过 500 万元。一般纳税人登记还须核对连续 12 个月或 4 个季度的应税销售额、适用的例外和实际登记状态。自然人和规定的非企业单位按实施条例单独判断。 [增值税法第九条](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [增值税法实施条例第七条及第三十六条](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html) · [税务总局公告 2026 年第 2 号](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5246538/content.html)。
- **小规模纳税人起征点。** 自 2026 年 1 月 1 日至 2027 年 12 月 31 日，按月为 10 万元，按季为 30 万元，按次或按日为每次或每日 1,000 元。按次纳税人同一日有多笔应税交易的，按日合计。允许差额扣除的，按扣除后的不含税余额判断起征点。销售额未达到起征点的，按规定免征增值税。达到或超过起征点的，按全部应税销售额计算缴纳，不能只对超过部分计税。核对其他减免、放弃优惠和开票情况，再按 `china-vat` 复核。 [增值税法第二十三条](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [财政部、税务总局公告 2026 年第 10 号](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247434/content.html)。
- **适用征收率。** 2026 年起简易计税法定征收率为 3%。2026 至 2027 年符合第 10 号公告条件的部分小规模纳税人应税交易减按 1% 征收。先确认交易类别、起征点及不动产、土地使用权等特殊情形。 [增值税法第十一条](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [财政部、税务总局公告 2026 年第 10 号第三部分](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247434/content.html)。
- **数电发票。** 税务总局自 2024 年 12 月 1 日起在全国推广数电发票。记录实际开票、受票和确认用途的情况，涉及开票、异常凭证或红字更正时进入 `cn-fapiao-einvoice` 复核。 [税务总局公告 2024 年第 11 号](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html)。

## 需要收集的事实

| 承接项目 | 记录与核对 |
| --- | --- |
| 所属期与主体 | 起止日期、税务登记状态、登记主体、行业和经营地。仅记录必要的去标识化引用。 |
| 自然人所得 | 住所与居住天数、合同和付款摘要、所得类别、扣缴与已缴税额、可证明的扣除。 |
| 企业经营 | 主体类型、经营活动、会计收入和税务销售额、账簿、主要合同、优惠的法律和资格依据。 |
| 增值税与发票 | 一般或小规模登记、月或季的应税销售、发票类型、特殊交易和历史更正。 |
| 有员工或聘用人员 | 区分员工和服务提供者，记录工作地、工资或报酬及已扣缴摘要。进入 `cn-iit` 和适用的 `cn-social-insurance`。 |
| 跨境付款或收入 | 标明付款方、收款方和服务地，区分股息、许可费与服务。按事项进入 `cn-withholding`、`cn-iit` 或 `china-vat`。 |
| 书立合同或营业账簿 | 记录凭证类别、日期和金额，进入 `cn-stamp-tax` 判断是否应税。 |

不要在聊天记录、共享底稿或下游摘要中收集账户凭证、完整身份号码或原始银行账户号码。保留必要的金额、期间和受控资料引用。资料不足时将该项标注为待核对。把银行与账簿、发票及已申报金额的差异交由复核人员判断。

## 交给申报组装技能

向 `cn-return-assembly` 传递去标识化工作摘要，记录 `tax_year`、主体类型、居民身份和登记地、`tax_status`、各税种实际所属期、金额及凭证引用、`downstream_skills_to_load`、`compliance_risk_flags` 和 `open_flags`。列出不适用分支及依据。对未知字段保留待核对标记。外资准入、个人跨境、税收协定、关联交易和优惠使用条件留给相应技能及具备资质的复核人员。承接与汇总阶段只制作底稿，申报由纳税人或其授权代理人经复核后处理。

<!-- openaccountants-cta-block -->

---

## Talk to a verified accountant

This guide is maintained in the
[ryanduguid/openaccountants fork](https://github.com/ryanduguid/openaccountants).
Check its quality tier, recorded review status and cited sources before use.
Choose a practitioner whose credentials and engagement scope you have verified.
The links below are optional upstream services; they do not publish or verify
this fork's changes.

- Upstream connection service: https://www.openaccountants.com/connect
- Upstream accountant network: https://www.openaccountants.com/network

> **General reference only.** This document does not constitute tax, legal, or
> financial advice. Verify figures against the cited primary sources or with a
> licensed professional before relying on them.
