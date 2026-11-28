# 20261128T2127Z — 六轮实际交付与科学边界

执行时间：2026-11-29 05:27起，子轮最后VERIFIED为05:51:32（Asia/Shanghai）；汇总2026-11-28T21:54:49.633ZUTC。新提交基线 [2cf9d6f](https://github.com/janeytlin-eng/game-owl-ket/commit/2cf9d6f9c0fd63b7d50f65ed61f13aba5df562e8)，六轮最后计数提交 [480df879](https://github.com/janeytlin-eng/game-owl-ket/commit/480df879d45c4b482b4fc4db4561f8b907036fc7)。

- 本次完成6轮，均有RESEARCH_READY、IMAGE_GENERATED、REVIEWED、ARCHIVED、VERIFIED实际阶段；7次imagegen输出（含#44失败首稿）。生产归档完成不等于科学通过。
- 先补旧20261128T2028Z第3–6轮，旧批次累计6/6（跨调用，不称本次六轮同批成功）；再完成20261128T2127Z第1–2轮，当前批次累计2/6，下一子轮3/6。其他PARTIAL批次0；历史COMPLETED与去重记录保留，无有效并发lease，结束租约已清。
- 本次新增物种0、修订物种6。原图物种去重207/251，版本1566→1572；原1566个概念PNG/JPG/JPEG的路径与blob全部保留。manifest记录1521→1527，不把版本/清单行当物种数。未发现需变更251名录的核实依据；剩余名录差集仍需对照，不能宣布全清单完成。
- 本轮局部PASS_WITH_LIMITATIONS 5，NEEDS_REVISION 1（#44）；科学完整通过0。历史用户确认仍仅适用于原确认版本，未新增确认；全库待科学校对/待修正互斥总数未知，不能用本轮5/1冒充全库状态。

|本次轮次|账本轮次|原图（提交固定版本）|本轮实际复查|VERIFIED证据|计数账本提交|
|---|---|---|---|---|---|
|1/6|20261128T2028Z 3/6|[44-strix-uralensis-v9](https://github.com/janeytlin-eng/game-owl-ket/blob/84c75fda4bc87fc0baca873ae84628a8910dea49/owl-pet/design/concepts/44-strix-uralensis-v9.png)|两次编辑：卷圈减少但新横带过于规则，仍待修正。 NEEDS_REVISION|[2a42ac78](https://github.com/janeytlin-eng/game-owl-ket/commit/2a42ac78ec2447ba2c58b0ed789e2934b753e84e)|[78182400](https://github.com/janeytlin-eng/game-owl-ket/commit/781824002e7efd4ea78142a5a47e1297fdbe342f)|
|2/6|20261128T2028Z 4/6|[41-glaucidium-cobanense-v9](https://github.com/janeytlin-eng/game-owl-ket/blob/e7a8911f8880ce10cee403716841ff46d56da785/owl-pet/design/concepts/41-glaucidium-cobanense-v9.png)|红色型成年冠/翼白斑压低；不移用至棕色型或幼鸟。 PASS_WITH_LIMITATIONS|[9030b633](https://github.com/janeytlin-eng/game-owl-ket/commit/9030b633f388213f38e82283dc7e41f07763afa3)|[4fb4242b](https://github.com/janeytlin-eng/game-owl-ket/commit/4fb4242b37760a37f901d173dd505b0abec236db)|
|3/6|20261128T2028Z 5/6|[45-strix-seloputo-v8](https://github.com/janeytlin-eng/game-owl-ket/blob/8e70244f16880d7eabc9dd5318502c3b0038803c/owl-pet/design/concepts/45-strix-seloputo-v8.png)|成年腹部诊断横斑恢复深黑，保留幼鸟平衡振翅支撑。 PASS_WITH_LIMITATIONS|[e26e9bb2](https://github.com/janeytlin-eng/game-owl-ket/commit/e26e9bb205024c2bf253a3c48ce25b0ba5a244f9)|[67b012e9](https://github.com/janeytlin-eng/game-owl-ket/commit/67b012e98e2d794927edd9f63a40536f5ef9632c)|
|4/6|20261128T2028Z 6/6|[46-strix-ocellata-v8](https://github.com/janeytlin-eng/game-owl-ket/blob/3d0fbecdc7980d73ecc93df4d28ac33b9e18941b/owl-pet/design/concepts/46-strix-ocellata-v8.png)|补成年趾背细羽；裸露趾末/爪保留；幼鸟不改。 PASS_WITH_LIMITATIONS|[eb660384](https://github.com/janeytlin-eng/game-owl-ket/commit/eb6603845fca74ac2f8aa197eb4f3651e7a18d1e)|[a76442ad](https://github.com/janeytlin-eng/game-owl-ket/commit/a76442ad49ef62ce727ccc47294b4829e160f73d)|
|5/6|20261128T2127Z 1/6|[47-strix-leptogrammica-v14](https://github.com/janeytlin-eng/game-owl-ket/blob/b60b4be20d2eb9d5f37bf4f1a08f90daafef952e/owl-pet/design/concepts/47-strix-leptogrammica-v14.png)|成鸟虹膜改深褐；不将香港幼鸟/巢位移植进旧地域场景。 PASS_WITH_LIMITATIONS|[47060681](https://github.com/janeytlin-eng/game-owl-ket/commit/47060681a198e3c3e6742d8b445cf256115383ac)|[a51adb9a](https://github.com/janeytlin-eng/game-owl-ket/commit/a51adb9ac164dc8d8bca4fbee44fc52c2e173c72)|
|6/6|20261128T2127Z 2/6|[48-strix-nivicolum-v8](https://github.com/janeytlin-eng/game-owl-ket/blob/1579fb09a4e737ca6362ac884fbcff4ed038be6d/owl-pet/design/concepts/48-strix-nivicolum-v8.png)|成年细粉红眼睑，保留暗虹膜、黄绿角色喙及幼鸟未知。 PASS_WITH_LIMITATIONS|[18897d14](https://github.com/janeytlin-eng/game-owl-ket/commit/18897d14b2628b28c9b2036f03cdcb3051759b6d)|[480df879](https://github.com/janeytlin-eng/game-owl-ket/commit/480df879d45c4b482b4fc4db4561f8b907036fc7)|

## 逐项研究、完整提示和检查

- 44-strix-uralensis-v9：[研究/完整imagegen提示](../../research/species/44-strix-uralensis-v9.md)，[实际复查](../../research/reviews/44-strix-uralensis-v9-review.md)，[分阶段运行记录](../runs/20261128T2028Z-cycle3-20261128T2127Z-44-strix-uralensis-v9.json)。来源ID：UROW-BEKMANSUROV-2014-RC29；UROW-KAZAMA-JBBA-2005-P28-32；UROW-MIKKOLA-2013。
- 41-glaucidium-cobanense-v9：[研究/完整imagegen提示](../../research/species/41-glaucidium-cobanense-v9.md)，[实际复查](../../research/reviews/41-glaucidium-cobanense-v9-review.md)，[分阶段运行记录](../runs/20261128T2028Z-cycle4-20261128T2127Z-41-glaucidium-cobanense-v9.json)。来源ID：MIKKOLA-2013；GUPO-BSG-NATURAL-HISTORY-2026。
- 45-strix-seloputo-v8：[研究/完整imagegen提示](../../research/species/45-strix-seloputo-v8.md)，[实际复查](../../research/reviews/45-strix-seloputo-v8-review.md)，[分阶段运行记录](../runs/20261128T2028Z-cycle5-20261128T2127Z-45-strix-seloputo-v8.json)。来源ID：SOWL-NPARKS-FFW-2019；SOWL-MIKKOLA-2013-P322-323；SOWL-BESG-2022-P2。
- 46-strix-ocellata-v8：[研究/完整imagegen提示](../../research/species/46-strix-ocellata-v8.md)，[实际复查](../../research/reviews/46-strix-ocellata-v8-review.md)，[分阶段运行记录](../runs/20261128T2028Z-cycle6-20261128T2127Z-46-strix-ocellata-v8.json)。来源ID：MOWL-ELA-FACTFILE-2012；MOWL-MIKKOLA-2013-P324-325；MOWL-OWLPAGES-ID-2020；MOWL-DESHPANDE-WOC-2022。
- 47-strix-leptogrammica-v14：[研究/完整imagegen提示](../../research/species/47-strix-leptogrammica-v14.md)，[实际复查](../../research/reviews/47-strix-leptogrammica-v14-review.md)，[分阶段运行记录](../runs/20261128T2127Z-cycle1-20261128T2127Z-47-strix-leptogrammica-v14.json)。来源ID：BROW-KFBG-BREED-2026；BROW-MIKKOLA-2013-P326-327；BROW-BSS-IDENTIFICATION-2026。
- 48-strix-nivicolum-v8：[研究/完整imagegen提示](../../research/species/48-strix-nivicolum-v8.md)，[实际复查](../../research/reviews/48-strix-nivicolum-v8-review.md)，[分阶段运行记录](../runs/20261128T2127Z-cycle2-20261128T2127Z-48-strix-nivicolum-v8.json)。来源ID：HIML-TAIEOL-2013-YAMADAE；HIML-NTM-YAMADAE；HIML-MIKKOLA-2013。

#44首稿[原图](https://github.com/janeytlin-eng/game-owl-ket/blob/84c75fda4bc87fc0baca873ae84628a8910dea49/owl-pet/production/originals/44-strix-uralensis-v9-attempt1.png)及第二次编辑完整提示保留于run。首次用原始论文Fig3E作科学参考仍保留卷圈；第二次低细节重绘去圈却生成规则横带，判定负结果，不能称幼鸟科学校准成功。下一轮须同时约束不规则低反差斑驳与纹理频率，先找能匹配所选阶段的证据，不重复泛化柔化提示。

## 研究知识库与增量

[SOURCE_INDEX.md](../../research/SOURCE_INDEX.md)实际增量提交并全文回读。新增1条原始机构来源BROW-KFBG-BREED-2026，复用17个既有稳定ID，对应去重12种出版物/网页；Mikkola同一本书的6个历史物种专用ID作为别名，不算6本书。索引定位更正1：MOWL-ELA-FACTFILE-2012的“单页”更正为2个PDF页、折页引用1–6。国立公园转述TaiEOL不重复计独立来源。

新来源：嘉道理农场暨植物园，Brown Wood Owls Successfully Breed Again at KFBG，实际页面日期2026-05-29，[原始链接](https://www.kfbg.org/en/KFBG-blog/post/Brown-Wood-Owls-Successfully-Breed-Again-at-KFBG)，访问2026-11-29上海。原文和两幅原始实物照片已实际读/看：香港ticehursti、两幼鸟、发现时估计约三周、观察第14日与日龄不同、樟树鸟巢蕨巢位。不是斯里兰卡已知日龄样本，不能移植定年龄/首飞/巢位；原照片只链接及必要摘要，未复制进仓库。研究记录保存作者/机构、日期、原URL、阶段、事实、限制和设计推断。上传Mikkola实际可访问，本轮复查印刷380、322–324、326、329等相应页；#44复用印刷350–351既有依据；不复制整本书或第三方原图。

外部检索每子轮均执行，实际正文阅读与搜索线索分开。#44原始Raptors Conservation2014 p55 Fig3E和Kazama2005摘要支持受限阶段/枝条支撑，不能推广固定日龄；#41原始BSG正文/照片与图鉴约束色型；#45 NParks机构正文+原观察时间线；#46 Ela原始折页；#47新嘉道理原观察；#48台湾鸟类志/TaiEOL和博物馆正文。未读新线索不计验证依据。

## 经验与仍未知

[WORKFLOW_LESSONS.md](../WORKFLOW_LESSONS.md)记录问题—证据—修改—复查。#41色型羽区隔离、#45暖光下保留诊断黑斑、#46趾羽覆盖与裸皮颜色分别核查、#47仅成年虹膜、#48仅成年眼睑，均只宣称各本图局部应用有效；#44参考重绘未达完整保真，是负例。回看本轮各旧版本已有差异并保留旧图，不把成年规则传播到幼鸟或别种；#40幼鸟证据、#18/#23旧材料问题及其他既有队列仍未宣称解决。精确日龄、首飞、部分亚种迁移、雌雄站姿比例、精细羽界未知。本轮无全物种科学通过。

## 实际时间与错误

下表研究窗口为STARTED→首RESEARCH_READY（含检索/阅读/设计记录），生成和编辑为实际工具等待，上传为base64准备+blob传输+hash验证，归档窗口为最后上传开始→ARCHIVED（含提交/审查记录写入），不是纯网络性能。

|物种|研究窗口秒|生成等待秒|追加编辑等待秒|全部上传秒|最后归档窗口秒|
|---|---:|---:|---:|---:|---:|
|44-strix-uralensis-v9|160.6|37.5|35.8|35.8|27.7|
|41-glaucidium-cobanense-v9|33.1|42.1|0.0|19.4|29.7|
|45-strix-seloputo-v8|46.7|38.7|0.0|18.0|27.1|
|46-strix-ocellata-v8|82.3|96.7|0.0|19.7|28.6|
|47-strix-leptogrammica-v14|112.6|35.9|0.0|16.7|24.9|
|48-strix-nivicolum-v8|33.3|37.0|0.0|19.8|28.6|

生成+追加编辑等待合计323.599秒；blob准备/上传/hash合计129.470秒。#44重复编辑与#46单次96.655秒生成是本轮可观测耗时点；未取得平台超时遥测，不推断固定时间上限。未部署/切换外部API、未创建自动化、未修改AI Research Radio。

实际错误及恢复：首次大GitHub内容读取Transport closed后改读ref/原始文件成功；#41 web正文InternalError后直接取原站HTML成功；#46原始PDF首次HTTP406导致本地缺文件，Mozilla UA重试成功、实际渲染查看；#47旧2011PDF web TimeoutError，新2026机构原观察/照片成功，未冒称重读旧PDF；#47一次脚本SyntaxError修正后成功、未发生额外出图；汇总审计尚未结束时一次本地提前读文件readlength错误，待审计成功后再读取。所有生成、GitHub上传/提交本轮最终成功；无审批拒绝或强推。

## 远端回读与恢复

[完整回读收据](20261128T2127Z-full-readback.json)：在480df879d45c4b482b4fc4db4561f8b907036fc7固定提交，35个本次变更文件全文/全字节Git blobSHA1核对，13个PNG路径全部解码，JSON可解析，六个历史credit提交的账本+run逐一核对VERIFIED SHA、cycle和唯一run；#25两份既有原图完整下载、SHA256/PNG核对。全树非截断9178条，旧图1566个blob未变。

#25早已远端归档：[既有v6](https://github.com/janeytlin-eng/game-owl-ket/blob/480df879d45c4b482b4fc4db4561f8b907036fc7/owl-pet/design/concepts/25-glaucidium-brasilianum-cactorum-v6.png)，2,864,437字节，SHA256 729c187af12da587305c0c701c07440464896f5a6ada74431dfa3e7b19616ca1，未重复制作。fd9d70d本轮GitHub connector查询422 No commit found，不能当真实可恢复远端提交；不影响已实际读到的#25原图。

当前批次20261128T2127Z累计2/6，next_cycle3；其他未完PARTIAL批次0。下一子轮先读取最新main/账本/lease，再处理#44不规则mesoptile纹理与#40资料缺口等现存队列，不保证下次固定时长内完成。251全清单未完成，因此不暂停生产/汇报自动化。
