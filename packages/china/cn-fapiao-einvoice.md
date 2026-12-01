---
name: cn-fapiao-einvoice
description: 当被问及任何中国发票管理、增值税专用发票、增值税普通发票、数电发票（全面数字化的电子发票）、数字化电子发票、金税四期、电子税务局开票、发票真伪查验、红字发票、进项抵扣认证、税收分类编码、虚开发票风险或发票合规等相关问题时，必须使用本技能。触发短语包括："中国发票管理"、"增值税专用发票"、"增值税普通发票"、"专票"、"普票"、"数电发票"、"数字化电子发票"、"数电票"、"金税四期"、"金四"、"以数治税"、"电子税务局开票"、"发票真伪查验"、"红字发票"、"进项抵扣"、"勾选认证"、"税收分类编码"、"开票总额度"、"取消税控Ukey"、"异常凭证"、"走逃失联企业发票"、"虚开发票"、"China fapiao"、"special VAT invoice China"、"digital e-fapiao"、"Golden Tax Phase IV"、"e-invoice China"、"fully digitalized e-fapiao"。本技能涵盖 2026 税年中国境内发票开具、取得、抵扣、查验、红冲、异常处理及金税四期监管要点。本技能**不**计算增值税应纳税额（见 china-vat 技能），亦**不**处理企业所得税、个人所得税或社保（分别见对应技能）。涉及发票或金税四期的工作开始之前必须先阅读本技能。
jurisdiction: CN
category: invoicing
tax_year: 2026
last_updated: 2026-12-02
version: 1.2
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# 中国发票管理与数电发票

| 字段 | 取值 |
| --- | --- |
| 适用范围 | 2026 年中国内地常规增值税发票核对和数电发票处理 |
| 货币 | 人民币（CNY，元） |
| 贡献者 | Open Accountants 社区 |
| 验证状态 | 待定 — 须中国注册税务师签字 |

## 选择和开具发票

国家税务总局第 11 号公告自 2024 年 12 月 1 日起在全国推广数电发票。数电发票与纸质发票具有同等法律效力，采用单一联次及全国统一的 20 位号码。电子发票服务平台提供相关服务。部分纳税人的服务使用条件由省级税务机关确定。 [国家税务总局公告 2024 年第 11 号，第 1—5、13 条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html)

按实际交易、开票资格、购买方和税务处理选择票种。2026 年起，购买方为自然人或交易免征增值税时，不得开具增值税专用发票。财政、税务主管部门还可规定其他限制。小规模纳税人拟开具专用发票时，核实适用的自行开具或代开方式、是否放弃免税或减税及应使用的征收率。 [《增值税法实施条例》第 37 条](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html) · [国家税务总局公告 2026 年第 4 号](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5247426/content.html)

根据合同、发货或服务记录、付款及原票确定开票和申报期间。2026 年一般应税交易的纳税义务按收到销售款项或取得索取款项凭据的规则确定。先开票的，以开票日为准。书面合同约定付款日和无约定时的交易完成日按实施条例核实。 [《增值税法》第 28 条](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [《增值税法实施条例》第 39 条](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html)

核对发票种类、号码、日期、购销双方信息、项目、金额、税率或征收率、税额、价税合计及备注。确认适用的项目编码，按实际业务选择专用标签，例如建筑服务、成品油及报废产品收购。发票总额度为一个自然月内不含税开票总金额的上限，由税务机关授予并动态调整。需调整时，按主管税务机关确认的方式办理。 [国家税务总局公告 2024 年第 11 号，第 2—7 条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html)

## 收票、查验、确认用途及存档

在 [全国增值税发票查验平台](https://inv-veri.chinatax.gov.cn/) 或电子发票服务平台核对发票。将查验结果、合同、交付、付款和入账记录对应到同一交易。需要申报抵扣、申请相关退税或作规定的成品油用途处理时，在税务数字账户确认用途。确认错误可向主管税务机关申请更正。 [国家税务总局公告 2024 年第 11 号，第 9—11 条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html)

一般纳税人取得 2017 年 1 月 1 日起开具的规定凭证，按第 45 号公告自 2020 年 3 月 1 日起取消认证确认、稽核比对和申报抵扣期限。列明的凭证包括增值税专用发票、海关进口增值税专用缴款书、机动车销售统一发票和收费公路通行费增值税电子普通发票。申报仍须确认用途。2016 年底及以前的凭证适用各自的逾期或未按期申报规则。 [国家税务总局公告 2019 年第 45 号，第 1、8 条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194904/content.html)

按 2026 年增值税法规核实抵扣资格及凭证。符合条件的农产品收购或销售发票、进口缴款书、完税凭证及其他有抵扣功能的凭证有各自的适用条件。确认交易用途、凭证状态以及需要留存的材料，再计算进项税。 [《增值税法》第 16、22 条](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [《增值税法实施条例》第 11—12 条](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html) · [财政部、税务总局公告 2026 年第 13 号](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247494/content.html)

保存取得的电子会计凭证、必要的元数据及校验记录。仅以电子形式报销入账和归档时，核实财会〔2020〕6 号规定的条件。以电子会计凭证的纸质打印件报销入账归档时，同时保存电子凭证。数据标准的适用格式和归档过程按财会〔2025〕9 号及配套指南核实。 [财政部、国家档案局财会〔2020〕6 号](https://m.mof.gov.cn/czxw/202005/t20200513_3512876.htm) · [财政部等九部门财会〔2025〕9 号](https://kjs.mof.gov.cn/gongzuotongzhi/202505/t20250519_3964023.htm?type=2)

## 数电发票红冲和异常凭证

遇到销售退回、应税服务中止、销售折让或开票错误时，核对原蓝字发票及对方确认状态。需要调整销售额或销项税的，先按适用规定完成作废或红字处理。数电发票执行第 11 号公告第 8 条的流程。 [《增值税法实施条例》第 38 条](https://fgk.chinatax.gov.cn/zcfgk/c100010/c5246349/content.html) · [国家税务总局公告 2024 年第 11 号，第 8 条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html)

| 蓝字数电发票状态 | 常规处理 |
| --- | --- |
| 用途及入账均未确认 | 开票方发起红冲并开具红字数电发票。 |
| 用途或入账已经确认 | 开票方或受票方发起《红字发票信息确认单》，对方确认后由开票方开具红字数电发票。确认单发起后 72 小时内未经确认即自动作废。 |
| 已申报抵扣增值税 | 受票方按确认单税额暂从当期进项税额转出。取得红字数电发票后，与确认单一并作为记账凭证。 |

农产品、报废产品和光伏收购等专门情形适用公告所列的由开票方发起并直接开具红字数电发票的规则。已用于出口退税勾选确认的，按适用规定办理进货凭证信息回退。确认回退通过后再由开票方处理红冲。 [国家税务总局公告 2024 年第 11 号，第 8 条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html)

收到异常凭证通知后，记录通知、所属期、已申报金额及相关纳税信用条件。一般纳税人按第 38 号公告分别核对未抵扣、已抵扣以及出口退税等情况。对公告规定的已抵扣等情形，符合条件的 A 级纳税人可在收到通知之日起 10 个工作日内申请核实。核实结论及该通知决定转出、维持抵扣或后续申报。 [国家税务总局公告 2019 年第 38 号，第 3 条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194894/content.html)

## 工作底稿示例

以下为普通 13% 应税货物的部分退货示例。假设原票合规，受票方已申报抵扣，原销售不含税金额为 10,000 元，双方已核实本次退货不含税金额为 2,000 元。确认税率资格和实际所属期后按红字流程处理。 [《增值税法》第 10 条](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [国家税务总局公告 2024 年第 11 号，第 8 条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html)

| 项目 | 工作底稿金额 |
| --- | --- |
| 原始销项税额 | 1,300 元 |
| 部分退货对应税额 | 260 元，按确认单及红字发票核对 |
| 原票与红字税额的净额 | 1,040 元 |

核实纳税人和受票方资格、应税项目、电子平台的实际状态、凭证及所属期。涉及旧票种、过渡政策、免税或减税选择、特殊业务标签、跨境和出口退税、异常凭证、处罚或软件权限时，另行核对适用文件及实际通知。保持本地执业复核待定。

## 版本信息

**版本：v1.2 — 2026 税年**
**贡献者：Open Accountants 社区**
**验证状态：待定 — 须中国注册税务师签字**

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
