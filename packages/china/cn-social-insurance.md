---
name: cn-social-insurance
description: 处理中国大陆员工社会保险与住房公积金（五险一金）相关工作时必读本技能。涉及"中国社保"、"五险一金"、"养老保险"、"医疗保险"、"失业保险"、"生育保险"、"工伤保险"、"住房公积金"、"社保基数"、"缴费比例"、"社保申报"、"公积金缴存"、"社保税务征收"、"金税四期"、"外籍员工社保"、"延迟退休"等中文表述时触发；同时在英文场景下出现 "China social insurance"、"five insurances and one fund"、"Chinese pension"、"housing fund"、"China shebao gongjijin"、"China payroll statutory deductions"、"PRC social security"、"China provident fund" 等表述时也应触发。本技能为编排器（orchestrator），按月编制中国员工五险一金的缴费基数、单位与个人缴费金额、申报与缴纳节奏，并给出与个人所得税专项扣除的衔接口径。涵盖《社会保险法》《住房公积金管理条例》及各省/直辖市/计划单列市实施细则的通用框架；具体比例与基数上下限以"参保地"最新文件为准。
jurisdiction: CN
category: international
version: 1.1
tax_year: 2026
last_updated: 2026-12-02
review_status: pending_review
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# 中国大陆职工社会保险与住房公积金

按参保地、工资所属月、实际用工关系和适用的险种计算。下列上海参数仅适用于公告列明的期间和对象。工资个人所得税另按 `cn-iit` 或 `china-pit` 核对。现有资料等待当地专业人员复核。

## 全国适用规则

- **险种与缴费义务。** 按现行《社会保险法》核对职工基本养老、基本医疗、失业、工伤和生育保险。通常养老、医疗及失业由单位和职工缴费；工伤和生育按法定规则由单位缴费。生育保险与职工基本医疗保险按当地合并实施办法办理，核对征缴口径和待遇。 [社会保险法第10、23、33、44、53条](https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2023/art_e81d115419b4463ebb59ec46467fb136.html) · [国办发〔2019〕10号](https://www.nhsa.gov.cn/art/2019/3/25/art_53_1033.html)
- **登记与申报缴付。** 按现行《社会保险法》，单位一般应在成立之日起30日内办理单位社会保险登记，自用工之日起30日内为职工申请登记。单位按时足额申报缴费，代扣代缴职工应缴部分，并按月告知缴费明细。将登记、工资基数、扣缴和缴付凭证相互核对。 [社会保险法第57–60条](https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2023/art_e81d115419b4463ebb59ec46467fb136.html)
- **境内就业的外国人。** 按2024年修订规定，核对合法就业、实际用人单位或境内工作单位及五项社会保险。符合规定的单位一般自办理就业证件之日起30日内办理登记。适用国际社会保障协定时核对协定、险种、派遣期间和有效证明。 [在中国境内就业的外国人参加社会保险暂行办法，第2–4、9条](https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202509/t20250908_4194428.html)
- **住房公积金。** 按现行《住房公积金管理条例》另行办理登记、账户和缴存。按适用工资基数和地方核定比例分别计算单位、职工缴存额，职工部分由单位代扣。一般自每月发放工资之日起5日内汇缴，降低比例或缓缴按规定审批。 [住房公积金管理条例第13–20条](https://xzfg.moj.gov.cn/front/law/detail?LawID=521)
- **养老退休过渡。** 渐进式延迟法定退休年龄自2025年1月1日起实施。男职工逐步由60岁延至63岁，原55岁和原50岁退休的女职工分别逐步延至58岁和55岁。自2030年起按年度提高领取基本养老金的最低缴费年限，逐步从15年达到20年。按出生年月、人员类别及届时规定查表。 [全国人大常委会决定及办法](https://legalinfo.moj.gov.cn/zhfxfzzx/fzzxyw/202409/t20240913_506025.html)

## 上海普通在职职工示例

- **2026社保年度基数。** 自2026年7月1日起上海社保缴费基数上限为每月人民币37,731元，下限为7,546元。上海税务局公告所列的2026社保年度为2026年7月至2027年6月，其单位缴费工资申报安排为2026年5月1日至6月25日。核对实际工资、变化、核定基数及适用的补缴。 [上海税务局基数答复](https://shanghai.chinatax.gov.cn/bsfw/nszx/hdfk/202609/t481435.html) · [上海税务局2026年第1号通告](https://www.shanghai.gov.cn/gwk/search/content/ca6685bd116e4ff29a32303c6405851b)
- **上海医疗保险。** 沪医保规〔2026〕2号自2026年3月1日施行，有效至2027年2月28日。普通单位缴费率9%，其中医疗及生育保险8.5%，地方附加医疗0.5%。在职职工个人缴费率2%。核对适用人员、实际工资基数及后续期间公告。 [沪医保规〔2026〕2号](https://www.shanghai.gov.cn/gwk/search/content/921e047144694b61b6df8ca0c5ef2cfc)
- **上海工伤保险。** 沪人社规〔2026〕2号自2026年1月1日施行，有效至2030年12月31日。1至8类行业基准费率依次为0.2%、0.4%、0.7%、0.9%、1.1%、1.3%、1.6%和1.9%。核对经办机构确定的行业类别、浮动费率、登记变更和生效月份。 [沪人社规〔2026〕2号](https://www.shanghai.gov.cn/gwk/search/content/t0035_1438097) · [上海工伤保险浮动费率办法](https://www.shanghai.gov.cn/gwk/search/content/t0035_1438095)
- **上海住房公积金。** 自2026年7月1日调整，普通职工住房公积金基数上限每月人民币37,731元，下限2,740元。普通单位和职工各按5%至7%的整数比例缴存。参加补充公积金的，单位和职工各按适用的1%至5%整数比例缴存。核对新进或调入职工工资、约定比例、降比或缓缴核准和适用期间。 [沪公积金管委会〔2026〕3号](https://www.shanghai.gov.cn/gwk/affairs/content/0064%40f3d788ec72e9404ebcbf3d27fda98435)
- **上海申报和缴费记录。** 自2023年12月1日，适用单位按上海公告于每月15日前向税务部门自行申报缴纳社保费，职工部分由单位代扣代缴。核对电子税务局的所属期、节假日安排和实际申报、扣款回单及补缴情形。公积金凭证按另行适用的缴存规则留存。 [上海税务局2023年第2号公告](https://www.shanghai.gov.cn/gwk/search/content/091f00e8c3154b1f9e75d2d64ebd7d87) · [住房公积金管理条例第19条](https://xzfg.moj.gov.cn/front/law/detail?LawID=521)
- **2026年9月计算示例。** 假设上海某普通在职职工的社保和公积金核定基数均为人民币10,000元，单位和职工各按7%缴存普通住房公积金。单位医疗缴费900元，职工医疗缴费200元。单位和职工公积金各700元，合计1,400元。另核对养老、失业、工伤、补充公积金和工资扣缴。 [上海医疗费率](https://www.shanghai.gov.cn/gwk/search/content/921e047144694b61b6df8ca0c5ef2cfc) · [上海公积金基数与比例](https://www.shanghai.gov.cn/gwk/affairs/content/0064%40f3d788ec72e9404ebcbf3d27fda98435)

## 仍须核对的证据

取得实际参保地、用工和工资资料、各险种人员类别、基数和适用月份、养老和失业的当地当期费率、行业工伤类别及浮动幅度、住房公积金账户和比例。核对境外雇员、适用协定、补缴或豁免、税前扣除、电子申报结果及回单。其他城市应取得当地的正式公告。当地专业人员复核仍待完成。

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
