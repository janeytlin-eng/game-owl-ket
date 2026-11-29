# 2026-11-29 本次六生产子轮交付

Owner / invocation `20261129T0128Z`。开始2026-11-29 09:28:21上海（UTC01:28:21）；结束时间见最终账本。生产结果 PARTIAL_SCIENTIFIC：**本次完成6轮，新增物种0、修订6物种/6版本**。共6次实际内置imagegen，全部是既有组图局部编辑；逐次查看输出，不是6个计划。#56未解决项如实归队；其余5项仅局部PASS_WITH_LIMITATIONS，完整科学通过0，新用户确认0。

本次先接续最早PARTIAL `20261129T0027Z` 的3–6轮，使其跨触发累计6/6；再于当前`20261129T0128Z`完成1–2轮，当前累计2/6、下一子轮3/6。不是声称旧批次6轮在本次全做。其他未完批次0；交付时无有效lease、无在生产声明。不自动停用任务或修改调度/Radio/其他项目。

## 真实成果、原图与逐轮提交

|本次子轮|批次子轮|版本/行动|原图|VERIFIED提交|计数提交|结果|
|---|---|---|---|---|---|---|
|1/6|20261129T0027Z 3/6|56-bubo-virginianus-v7；幼鸟胸腹整体绒面表征实验|[原PNG](https://raw.githubusercontent.com/janeytlin-eng/game-owl-ket/9a8fe531c6f479e41e004437344634429809c4fd/owl-pet/production/originals/56-bubo-virginianus-v7.png)|[09b2a3a241](https://github.com/janeytlin-eng/game-owl-ket/commit/09b2a3a241e4d240ad824e789d94dbcef6b2988d)|[7c83131d53](https://github.com/janeytlin-eng/game-owl-ket/commit/7c83131d53ae2c3270604755c02bbc1eb31aacc7)|NEEDS_REVISION|
|2/6|20261129T0027Z 4/6|64-tyto-glaucops-v7；成年眼下淡棕洗/幼鸟年龄未知标签|[原PNG](https://raw.githubusercontent.com/janeytlin-eng/game-owl-ket/902c4ed9dad0b6d29fc5ef06f53b7dba20772440/owl-pet/production/originals/64-tyto-glaucops-v7.png)|[fa2589939e](https://github.com/janeytlin-eng/game-owl-ket/commit/fa2589939efea9b2cdc05e2f0de767f367edeb78)|[31136acdc3](https://github.com/janeytlin-eng/game-owl-ket/commit/31136acdc3efdaa5a6653b2cc2ec5be18cea6478)|PASS_WITH_LIMITATIONS|
|3/6|20261129T0027Z 5/6|65-tyto-soumagnei-v7；成年眼下至喙基柔棕洗；幼色仍暂定|[原PNG](https://raw.githubusercontent.com/janeytlin-eng/game-owl-ket/3441125ad927ae1bfcfc8fd1cd6ea481f92b1f4b/owl-pet/production/originals/65-tyto-soumagnei-v7.png)|[4000162a7b](https://github.com/janeytlin-eng/game-owl-ket/commit/4000162a7b97616f1fd3d4471667c80171904d2a)|[8e657489d7](https://github.com/janeytlin-eng/game-owl-ket/commit/8e657489d7fe9b1b93440d6f8280ec32a1ab0110)|PASS_WITH_LIMITATIONS|
|4/6|20261129T0027Z 6/6|66-tyto-capensis-v7；成年下跗跖/裸趾去粉紫转灰黄|[原PNG](https://raw.githubusercontent.com/janeytlin-eng/game-owl-ket/13e20bfe2699d13e5e795010b84d6df687e12d7f/owl-pet/production/originals/66-tyto-capensis-v7.png)|[c968acc898](https://github.com/janeytlin-eng/game-owl-ket/commit/c968acc898a7c21ad5dad1cb335e932b743318d9)|[c523182cbf](https://github.com/janeytlin-eng/game-owl-ket/commit/c523182cbf573eafcd01e8af7250b53dffef2aa6)|PASS_WITH_LIMITATIONS|
|5/6|20261129T0128Z 1/6|67-pulsatrix-perspicillata-v8；成年黑颏与白喉半领分区|[原PNG](https://raw.githubusercontent.com/janeytlin-eng/game-owl-ket/7dbc4448cff2fc15d9a2fc4feba672f918fdc226/owl-pet/production/originals/67-pulsatrix-perspicillata-v8.png)|[aa78fe2d53](https://github.com/janeytlin-eng/game-owl-ket/commit/aa78fe2d53448173dbf4fd3d6e50f49ff4907d63)|[52601727a7](https://github.com/janeytlin-eng/game-owl-ket/commit/52601727a7b7fe8090f9395cb7b51279faf1ef9b)|PASS_WITH_LIMITATIONS|
|6/6|20261129T0128Z 2/6|68-tyto-tenebricosa-v8；成年下腹腿羽中和暖黄|[原PNG](https://raw.githubusercontent.com/janeytlin-eng/game-owl-ket/7daaa51b06a9fa7feabf75cb86bafbececbfaa2a/owl-pet/production/originals/68-tyto-tenebricosa-v8.png)|[977c017430](https://github.com/janeytlin-eng/game-owl-ket/commit/977c017430aefebb8795e30cddaedd4e0918c53e)|[267a3f19b8](https://github.com/janeytlin-eng/game-owl-ket/commit/267a3f19b88eeb64b0ce36cec731462e1993e575)|PASS_WITH_LIMITATIONS|

每版均含成年雄鸟、成年雌鸟、幼鸟。图中的分性别称谓是设计角色，不代表照片分性别测量；不由雌体质量平均值推固定站高。原v1及各历史版/确认不覆盖。原图production/originals与design/concepts内容同hash，各轮记录保存字节/SHA256/Gitblob、完整提示、阶段时间、研究/实际复查。

## 研究索引与实际读取边界

索引`owl-pet/research/SOURCE_INDEX.md`增量保存：新增稳定来源ID **1**（MRO-OWLPAGES-2020），复用已有不同ID **13**，合计14不同ID；六轮来源使用次数19，其中新增引用1、旧源复用18。同一书/网页复用不计新来源。3个原发育研究仅历史已核验记录复用（Ramamonjisoa/Gomes/Hyem），本次未重读其原文/照片；其余11不同ID本次实际读到文本，IOC另实际重看第14页照片。新网页为共享图鉴书目的二手综合，不是独立发育测量。

|本次轮|新增/复用ID数|物种、主题与来源ID|
|---|---|---|
|1|0/2|GHO-IOC-AGECHART-2017；WHSO-MIKKOLA-2013|
|2|0/3|WHSO-MIKKOLA-2013；AFO-OWLPAGES-2020；AFO-CURTI-2018|
|3|1/2|MRO-OWLPAGES-2020；WHSO-MIKKOLA-2013；MRO-RAMAMONJISOA-2014-P56-57-75-77|
|4|0/3|WHSO-MIKKOLA-2013；AGO-OWLPAGES-2020；AGO-BLSA-RDB-2025|
|5|0/4|WHSO-MIKKOLA-2013；SPO-OWLPAGES-CURRENT；SPO-PEREGRINE-ACCOUNT-2026；SPO-GOMES-ETAL-2011-P4-5|
|6|0/4|WHSO-MIKKOLA-2013；GSO-NSWSC-2008；STYO-OWLPAGES-2020；GSO-HYEM-1979-P20-22|

上传Mikkola2013指南本次可访问并实际读取印刷262、95、98–99、104、310、114页（PDF264、97、100–101、106、312、116）。来源标题/作者/年份/URL/页节/适用发育阶段/可信度限制及设计推断均见各物种研究及索引。Curti2018原始PDF本次恢复实际17–18页文字读取1次，明确2017 Palmchat巢个案已有资料，澄清旧OwlPages“繁殖未知”概括适用范围1处；未把Palmchat事件套到本图松枝幼鸟。#65初误URL?s=70不可访问，经检索正确?s=100后实读，错误记录保留；不引用错误种内容。

## 实际检查、迭代与未解决项

### 56-bubo-virginianus-v7

实际查看v7与v6：幼鸟胸腹长蕨叶状轮廓减少，绒羽变细且对比低，但腹部仍有规则下垂细丝/小弧环，并未达到p14真实照片的弥散羽面；NEEDS_REVISION。形成的闭合横斑翼/短尾、黄眼灰喙小耳羽和两足抓斜枝保持，成年眼/喙/条纹/白喉/足羽及尺寸保留，科学待定标签不变。问题—证据—改动—复查：原照弥散绒→整体短散羽片表征→细丝减弱而旧轮廓先验残留，策略未证明解决，停止同配方重复。#44/#58最近负例记录回查，未实际改它们不计成果；本轮不是原照片精确48日龄重现。年龄/性别/亚种/首飞/比例/羽序未知。新0复用2，原图鉴页262和IOC页1/14/像素实际读看。

[研究/完整提示](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/species/56-bubo-virginianus-v7.md) · [实际审查](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/reviews/56-bubo-virginianus-v7-review.md) · [运行记录](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/production/runs/20261129T0027Z-cycle3-20261129T0128Z-56-bubo-virginianus-v7.json)

### 64-tyto-glaucops-v7

实际查看v7：成人眼下缘极淡棕洗色可见但幅度微小，灰心脸和橙褐边未变暖面罩，暗眼/原喙/细纹上体/箭斑下体/灰褐趾抓枝保留。幼鸟残绒/形成闭翼/较短尾与双足松枝支撑完整；Older juvenile age unknown与科学待定页脚清楚。局部PWL，仅小羽区色调+证据标签；色度/喙色冲突/年龄/飞行/比例未解。Curti2018原文恢复说明具体巢位已知，OwlPages未知繁殖为过宽旧概括，适用范围澄清1/访问恢复1，无新出版物。不能把2017棕榈叶乞食事件当本图松林鸟年龄/巢位证据，未画掌巢也不称首次飞行。新0复用3；#56绒纹规则不迁移成年脸，未对比不声称幼鸟科学改善。

[研究/完整提示](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/species/64-tyto-glaucops-v7.md) · [实际审查](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/reviews/64-tyto-glaucops-v7-review.md) · [运行记录](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/production/runs/20261129T0027Z-cycle4-20261129T0128Z-64-tyto-glaucops-v7.json)

### 65-tyto-soumagnei-v7

实际v7成人眼下至浅灰喙基棕洗可见，脸盘大部仍淡黄白、外缘棕色未成黑面罩，黑眼/灰喙/赭红细斑身羽/烟灰裸趾和抓枝保持。幼鸟全形/绒羽覆盖/腹足洞底支撑/无成熟翼尾及原provisional色彩说明不变。局部PWL；成年色区的方向有二手来源与图鉴支持，色度未测；幼鸟色/裸部/实际龄日/羽序/首飞/比例仍科学待定。新1 MRO-OWLPAGES-2020为二手非独立发育实测，复用2；初URL?s70不可访问后发现正确100并实读，未引用错误种资料。原论文仅历史复用且无新照片。问题—来源—修改—复查：adult浅脸缺细棕洗→限定眼下喙基加淡洗→可见局部色差，但不因此宣称幼鸟科学改善；#64相似色区不等于两个物种同一脸色/性别模式。

[研究/完整提示](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/species/65-tyto-soumagnei-v7.md) · [实际审查](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/reviews/65-tyto-soumagnei-v7-review.md) · [运行记录](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/production/runs/20261129T0027Z-cycle5-20261129T0128Z-65-tyto-soumagnei-v7.json)

### 66-tyto-capensis-v7

实际查看v7：两成年下跗跖/裸趾粉紫减少转低饱和灰黄，暗爪/趾骨走向/草地接触保持；上腿羽边界稍显硬，稀疏刚毛在缩图不宜量化。成年细白点深背、浅色横斑飞羽、不同暖脸、暗眼浅喙保留，幼鸟暗无白点背/长腿地面支撑保持，未加成熟幼背斑。PWL局部颜色，不称科学全通过。新增0复用3；图鉴与专家共享源不算独立三份实测，BLSA灰足与淡黄灰相容但无校准色值。色区证据应用可见，尚未证明定量还原；不迁移#65未知幼裸部或统一雌雄尺寸。精确年龄/羽序/飞行/比例未知，页脚和ageunknown可读。

[研究/完整提示](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/species/66-tyto-capensis-v7.md) · [实际审查](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/reviews/66-tyto-capensis-v7-review.md) · [运行记录](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/production/runs/20261129T0027Z-cycle6-20261129T0128Z-66-tyto-capensis-v7.json)

### 67-pulsatrix-perspicillata-v8

实际看v8，两成年喙下中央小黑颏可见，下面白喉半领未涂黑，白眉颊须/黄眼角色喙/暗胸素腹/暗素覆羽及横斑飞尾/乳黄足羽和暗爪抓枝均保留。幼鸟白绒暗脸、抬起的有横斑形成翼/对侧覆羽及足底洞床支撑不变；精确龄/飞行仍未知，既有幼绒笔触未科学校准。PWL仅成年颏喉分区；问题原颏混入白喉→书与专家blackchin/whitethroat→小中央黑区→实际分界可见。没有新的独立实测或幼体改良，新增0复用4（其中Gomes仅历史，页定位冲突未解决）。经验规则限定物种和羽区，不把别种白喉黑颏当通用模板、不将幼体伸翼视为会飞。

[研究/完整提示](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/species/67-pulsatrix-perspicillata-v8.md) · [实际审查](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/reviews/67-pulsatrix-perspicillata-v8-review.md) · [运行记录](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/production/runs/20261129T0128Z-cycle1-20261129T0128Z-67-pulsatrix-perspicillata-v8.json)

### 68-tyto-tenebricosa-v8

实际看v8：成年下腹/股部/腿羽奶黄色减少呈低饱和灰棕，较暗白点胸仍渐浅，细暗横斑杂纹和羽边保留，非涂成黑腹；原深飞羽/较显尾横斑/暗脸眼浅喙/灰裸趾暗爪抓枝未动。幼鸟灰绒/萌羽/洞底足支撑和unknownage标签完整，未套成年灰腹细纹。局部PWL，仅色向不定量科学校准。新0复用4（Hyem仅历史）；未读取新发育影像，仍未知幼龄/羽序/飞行/比例/色度。问题偏奶褐→NSW灰腹腿条纹+书dusky→中和保留条纹→实际可见，经验只应用此Australian nominate成人；不把2008合并分类用来改251，也不抹掉naturallybarredvariation。

[研究/完整提示](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/species/68-tyto-tenebricosa-v8.md) · [实际审查](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/research/reviews/68-tyto-tenebricosa-v8-review.md) · [运行记录](https://github.com/janeytlin-eng/game-owl-ket/blob/0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5/owl-pet/production/runs/20261129T0128Z-cycle2-20261129T0128Z-68-tyto-tenebricosa-v8.json)

本次#56源照弥散绒面与概念规则长丝仍不一致：修改使纹理减弱但未消除，故NEEDS_REVISION，不能把降对比当有效解决。回查#44/#58负例旧记录，未改它们、不计成果；后续需原始羽面形状/阶段参照约束后再试，不能重复同提示凑修订。#65幼鸟色/裸部仍暂定；#64喙色源间冲突、#67发育原论文页定位冲突、各幼精确龄/首飞/比例/羽序未解。#66/67/68局部成人规则不迁移到幼鸟或其他物种。

终查发现恢复归档使#65完全相同id/path/hash的manifest行重复登记一次，已在`0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5`去掉重复行，不删旧图/提交/记录、不重计轮数。#65运行记录保留重复IMAGE_GENERATED/REVIEWED/ARCHIVED阶段历史，实际只生成1张，不说重复阶段等于新生产轮。幂等经验已用于去重，未做崩溃注入实验；不声称通用恢复验证完成。全体六轮的远端计数均唯一。终查第一版校验器因假定末5阶段恰无重复而失败；调整为验证必需阶段按序存在及完成计数唯一，保留重复历史，不假装初次校验无错误。

## 全清单事实与接续

以本次main递归树非截断和原图文件为证，编号图1590→1596；原1590个blob全部保留。按学名及既有Pseudoscops grammicus→Asio grammicus别名合并，有归档图物种 **207/251**（不是科学通过数）；同种多版本与重复编号不重计，未核实名录变化，251范围保留。manifest1545→1551行（去重后），字段scientifically_verified=true行0。尚未完成全库互斥审查，已确认物种数/待科学校对数/待修正全库数未知；历史少数特定版本用户确认不转移新修订。本次未归档生成图0（六张均远端回读），新增物种0。

#25远端原图与concept均存在并将实读完整字节/SHA256及PNG解码验证；fd9d70d远端API422“No commit found”，不等于图片缺失，不重复重建。完整终查证据在同目录`20261129T0128Z-readback.json`，逐轮时间在`20261129T0128Z-cycles.json`。交付汇总提交后还会回读本报告/索引/账本/凭据文件。无CLI/浏览器失败推断，无后台持续生产/ETA断言。

下一子轮：严格接续`20261129T0128Z` 3/6，先读最新main/lease/run；优先有实物依据的绒羽待修正项目，资料不足则转可推进物种。44种计数差集和#40资料缺口仍需清单逐项核实，不能把有图当完成。全251图集与整批科学审查尚未完成，未触发最终暂停条件。

## 时间证据与瓶颈

|版本|研究持久化窗口秒|生成等待秒|研究就绪至图持久化秒|审查持久化窗口秒|归档窗口秒|回读至VERIFIED秒|
|---|---:|---:|---:|---:|---:|---:|
|56-bubo-virginianus-v7|41.067|38.745|87.104|4.469|4.948|19.035|
|64-tyto-glaucops-v7|41.952|47.09|96.087|5.626|5.257|21.714|
|65-tyto-soumagnei-v7|48.969|36.869|88.51|5.309|130.528|84.643|
|66-tyto-capensis-v7|5.697|39.566|82.286|5.032|6.267|31.616|
|67-pulsatrix-perspicillata-v8|4.511|35.257|75.346|4.682|4.541|33.876|
|68-tyto-tenebricosa-v8|4.579|38.06|79.988|5.215|4.683|18.183|

六次工具均是编辑，表中生成等待是实测imagegen调用等待；没有额外第二次编辑。各阶段窗口含阅读/交互/提交开销，不是纯CPU/上传计时；#65重复持久化使窗口增大，不能归因于平台强制超时。初读与预读不全落在STARTED研究窗口，不能据窗口短宣称无需研究。纯上传独立耗时未知，未取得固定时长/平台超时遥测。当前证据只表明六个不同局部修订端到端已归档，不能推断每小时必定6组。外部API未部署/未切换。

终查通过：在`0fb7b781b907f6de99213dcbbbd8e97e8fc45ef5`实际完整回读34变更文件，Gitblob校验、12个PNG解码、JSON/UTF8通过；六个历史计数提交账本/运行记录均回读一致且唯一；#25两图完整SHA256一致、PNG可解码。最终汇总另提交回读，结束2026-11-29T01:54:26.424Z（UTC；上海+8小时）。
