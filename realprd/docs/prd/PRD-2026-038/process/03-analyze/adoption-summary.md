# 初版内容采纳率

| 你关心的问题 | 数字 | 怎么读 |
|---|---:|---|
| 文本采纳率 | **1.3%** | 初版内容逐字存留/初版内容单元 75;已排除无业务内容单元(排版/纯标注)2 条 |
| 语义采纳率 | **49.3%** | 同一分母;逐字+换说法但原义仍在;实质改变不计入 |

总单元 75 = 逐字保留 1 + 语义保留 36 + 实质改变 6 + 删掉 32

终版/初版单元体量比 **34.7%**:终版 26 单元 / 初版 75 单元。
文件体量:终版 1758 字节 / 初版 5773 字节。
> 体量比不是采纳率上限:一个终版单元可承接多个初版单元;体量也不能判断版本是否同层。
> 体量明显收缩:请复核版本用途,逐条区分合并压缩、设计性裁剪、错误删除与返工。

> 两率怎么比:文本率是机器逐字比对,语义率含模型逐单元判定(复核可改,不是实测读数)。
> 分母口径 units-2026-10-24——只能和同口径的数字横向比;口径一换,同一对文件的率也会变。

| 单元 | 状态 | 终版位置 | 一句话 |
|---|---|---|---|
| U001 | 语义保留 | - | Same requirement title; analysis suffix removed |
| U002 | 改写 | - | 实质变化: 2026-10-29 changed to 2026-10-30; no business-rule change; Version date updated |
| U003 | 语义保留 | - | Same named PM in page header |
| U004 | 删掉 | - | Input/current-production verification text moved out of the reader version; retained internally |
| U005 | 语义保留 | - | Same BRD source link in header |
| U006 | 删掉 | - | Input/current-production verification text moved out of the reader version; retained internally |
| U007 | 语义保留 | - | Both cart and settlement scenarios remain in section 2 |
| U008 | 语义保留 | - | Scope remains pass-through only, with no local newcomer judgement or pricing change |
| U009 | 语义保留 | - | Section 2 preserves the app identifier and source string 5 |
| U010 | 语义保留 | - | App identifier still comes from caller gateway data rather than a screenshot example |
| U011 | 删掉 | - | Input/current-production verification text moved out of the reader version; retained internally |
| U012 | 改写 | - | 实质变化: Pending schedule became planned 2026-11-24; technical verification stayed internal; Schedule … |
| U013 | 语义保留 | - | Original query result is returned without adding a new result-object modification |
| U014 | 删掉 | - | Input/current-production verification text moved out of the reader version; retained internally |
| U015 | 删掉 | - | The footer keeps an incomplete-review warning, but not the original specific failed-stage fact |
| U016 | 删掉 | - | Draft/review disclaimer survives, but the statement about main-flow substitution after loaded knowledge is … |
| U017 | 语义保留 | - | Background remains in section 1 |
| U018 | 删掉 | - | Historical homepage-popup background was shortened |
| U019 | 语义保留 | - | Section 1 preserves buy-and-use in store-detail and settlement scenarios |
| U020 | 语义保留 | - | Platform still passes the food-app source during the card query |
| U021 | 语义保留 | - | Functional requirements are now concentrated in section 2 |
| U022 | 语义保留 | - | Cart source pass-through remains as a table scenario |
| U023 | 删掉 | - | Analysis labels, risk-frame labels or reasoning comments were intentionally cropped for the reader version |
| U024 | 语义保留 | - | Original query/result path is reused with two additional business inputs |
| U025 | 语义保留 | - | Cart query to card SOA and return for store-detail consumption remain |
| U026 | 语义保留 | - | App identifier still comes from caller gateway input |
| U027 | 语义保留 | - | Source string 5 remains; payload-container wording was removed without changing the inputs |
| U028 | 语义保留 | - | No local newcomer selection or price rewriting |
| U029 | 语义保留 | - | SOA still determines qualification, product and price; the result flows back unchanged |
| U030 | 改写 | - | 实质变化: Platform no longer declares channel-isolation validation as its own rule; Pricing responsibil… |
| U031 | 语义保留 | - | Settlement source pass-through remains as a table scenario |
| U032 | 删掉 | - | Analysis labels, risk-frame labels or reasoning comments were intentionally cropped for the reader version |
| U033 | 语义保留 | - | Original query path is reused; only source information is extended |
| U034 | 语义保留 | - | Settlement passes the source to SOA and consumes the original result |
| U035 | 语义保留 | - | Both scenarios use the same identifier/source information table |
| U036 | 语义保留 | - | Both entrances remain explicitly covered in requirements and acceptance |
| U037 | 语义保留 | - | Qualification remains the downstream SOA responsibility |
| U038 | 语义保留 | - | No new qualification judgement in the platform |
| U039 | 删掉 | - | Analysis labels, risk-frame labels or reasoning comments were intentionally cropped for the reader version |
| U040 | 删掉 | - | Other-team UI or order identity-recording work was removed from platform scope exposition |
| U041 | 删掉 | - | Analysis labels, risk-frame labels or reasoning comments were intentionally cropped for the reader version |
| U042 | 删掉 | - | Extra boundary or failure rule/acceptance removed following user scope correction; genuine rework, not only… |
| U043 | 删掉 | - | Extra boundary or failure rule/acceptance removed following user scope correction; genuine rework, not only… |
| U044 | 删掉 | - | Extra boundary or failure rule/acceptance removed following user scope correction; genuine rework, not only… |
| U045 | 删掉 | - | Extra boundary or failure rule/acceptance removed following user scope correction; genuine rework, not only… |
| U046 | 删掉 | - | Extra boundary or failure rule/acceptance removed following user scope correction; genuine rework, not only… |
| U047 | 删掉 | - | Extra boundary or failure rule/acceptance removed following user scope correction; genuine rework, not only… |
| U048 | 删掉 | - | Input/current-production verification text moved out of the reader version; retained internally |
| U049 | 逐字保留 | 终版第32行 | 逐字保留 |
| U050 | 删掉 | - | Standalone table header was replaced by prose/list structure |
| U051 | 语义保留 | - | Acceptance 1 merges both entrances and still requires receipt of identifier and string 5 |
| U052 | 语义保留 | - | Acceptance 1 still covers settlement receipt of the same source information |
| U053 | 改写 | - | 实质变化: Double-newcomer versus non-newcomer eligibility acceptance was removed; Acceptance narrowed t… |
| U054 | 删掉 | - | Extra boundary or failure rule/acceptance removed following user scope correction; genuine rework, not only… |
| U055 | 删掉 | - | Extra boundary or failure rule/acceptance removed following user scope correction; genuine rework, not only… |
| U056 | 语义保留 | - | Acceptance remains confined to platform pass-through and returned-result consistency |
| U057 | 语义保留 | - | Dependencies are preserved as a shorter section 3 |
| U058 | 删掉 | - | Standalone table header was replaced by prose/list structure |
| U059 | 语义保留 | - | Caller still supplies the identifier and access source |
| U060 | 改写 | - | 实质变化: Channel isolation, returned identity enumeration and source-allocation confirmation were remo… |
| U061 | 删掉 | - | Other-team UI or order identity-recording work was removed from platform scope exposition |
| U062 | 删掉 | - | Other-team UI or order identity-recording work was removed from platform scope exposition |
| U063 | 删掉 | - | Technical confirmation section removed rather than renamed |
| U064 | 删掉 | - | Input/current-production verification text moved out of the reader version; retained internally |
| U065 | 删掉 | - | Input/current-production verification text moved out of the reader version; retained internally |
| U066 | 删掉 | - | Input/current-production verification text moved out of the reader version; retained internally |
| U067 | 改写 | - | 实质变化: Conflicting-date confirmation changed to planned launch on 2026-11-24; Latest launch date spe… |
| U068 | 语义保留 | - | Provenance link and review status are compressed into the footer |
| U069 | 语义保留 | - | Original BRD is accessible from the header rather than a source-folder pointer |
| U070 | 语义保留 | - | Same process/evidence.md reference in footer |
| U071 | 删掉 | - | Knowledge-write policy retained only in internal process records |
| U072 | 删掉 | - | Latest header identifies a draft, but does not identify main-flow fallback authorship |
| U073 | 删掉 | - | The footer does not retain the explicit failed writer/design/logic/reality stage enumeration |
| U074 | 语义保留 | - | Draft still awaits independent PRD review |
| U075 | 语义保留 | - | Draft is not represented as formally reviewed or delivered |
