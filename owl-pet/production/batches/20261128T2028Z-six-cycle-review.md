# 2026-11-29 本次六生产子轮交付 · 20261128T2028Z

本次完成6轮（制作/查看/研究/归档/验证完整），新增0、修订6种/6版本：#39–44均v8。8次实际imagegen调用；#41与#44各二次编辑。仅#39/#42/#43三组局部PASS_WITH_LIMITATIONS；#40/#41/#44三组NEEDS_REVISION。科学通过0、新用户确认0。生产归档完成≠六组修复成功。

先接续最早PARTIAL 20261128T1929Z 的3–6/6，旧批次跨次补齐6/6；再开20261128T2028Z 1–2/6。当前批次累计2/6，下一子轮3/6，其他未完批次0，lease空。未把跨触发完成说成本次同批六轮成功；未改任何其他自动化/AI Research Radio/API配置。

## 原图、检查与真实提交
| 版本 | 批次/轮 | 原图 | 实际结果 | VERIFIED SHA/研究/运行 |
|---|---|---|---|---|
| 39-glaucidium-griseiceps-v8 | 20261128T1929Z · 3/6 | [原图](../../design/concepts/39-glaucidium-griseiceps-v8.png) | PASS_WITH_LIMITATIONS | [588a33d](https://github.com/janeytlin-eng/game-owl-ket/commit/588a33df3d6b337a0aa9bd95c194f1475ac6e9ce) · [研究/完整提示](../../research/species/39-glaucidium-griseiceps-v8.md) · [审查](../../research/reviews/39-glaucidium-griseiceps-v8-review.md) · [运行](../runs/20261128T1929Z-cycle3-20261128T2028Z-39-glaucidium-griseiceps-v8.json) |
| 40-glaucidium-nubicola-v8 | 20261128T1929Z · 4/6 | [原图](../../design/concepts/40-glaucidium-nubicola-v8.png) | NEEDS_REVISION | [7d40cdd](https://github.com/janeytlin-eng/game-owl-ket/commit/7d40cddd7a23c4d39c8e722cdc80b94c45670aa3) · [研究/完整提示](../../research/species/40-glaucidium-nubicola-v8.md) · [审查](../../research/reviews/40-glaucidium-nubicola-v8-review.md) · [运行](../runs/20261128T1929Z-cycle4-20261128T2028Z-40-glaucidium-nubicola-v8.json) |
| 41-glaucidium-cobanense-v8 | 20261128T1929Z · 5/6 | [原图](../../design/concepts/41-glaucidium-cobanense-v8.png) | NEEDS_REVISION | [ff8457c](https://github.com/janeytlin-eng/game-owl-ket/commit/ff8457c13c64360aa2c13dd600fffc8fef1305b7) · [研究/完整提示](../../research/species/41-glaucidium-cobanense-v8.md) · [审查](../../research/reviews/41-glaucidium-cobanense-v8-review.md) · [运行](../runs/20261128T1929Z-cycle5-20261128T2028Z-41-glaucidium-cobanense-v8.json) |
| 42-athene-brama-v8 | 20261128T1929Z · 6/6 | [原图](../../design/concepts/42-athene-brama-v8.png) | PASS_WITH_LIMITATIONS | [2ce36af](https://github.com/janeytlin-eng/game-owl-ket/commit/2ce36af6f9cc8dc3e0cea301531e13e102dff166) · [研究/完整提示](../../research/species/42-athene-brama-v8.md) · [审查](../../research/reviews/42-athene-brama-v8-review.md) · [运行](../runs/20261128T1929Z-cycle6-20261128T2028Z-42-athene-brama-v8.json) |
| 43-athene-blewitti-v8 | 20261128T2028Z · 1/6 | [原图](../../design/concepts/43-athene-blewitti-v8.png) | PASS_WITH_LIMITATIONS | [2f7c42d](https://github.com/janeytlin-eng/game-owl-ket/commit/2f7c42d43b871c844b00ebc7f626b2199524fb87) · [研究/完整提示](../../research/species/43-athene-blewitti-v8.md) · [审查](../../research/reviews/43-athene-blewitti-v8-review.md) · [运行](../runs/20261128T2028Z-cycle1-20261128T2028Z-43-athene-blewitti-v8.json) |
| 44-strix-uralensis-v8 | 20261128T2028Z · 2/6 | [原图](../../design/concepts/44-strix-uralensis-v8.png) | NEEDS_REVISION | [6dd5822](https://github.com/janeytlin-eng/game-owl-ket/commit/6dd5822c6bbc61208b237a64a30f755464ee2cb6) · [研究/完整提示](../../research/species/44-strix-uralensis-v8.md) · [审查](../../research/reviews/44-strix-uralensis-v8-review.md) · [运行](../runs/20261128T2028Z-cycle2-20261128T2028Z-44-strix-uralensis-v8.json) |

每轮RESEARCH_READY、IMAGE_GENERATED、REVIEWED、ARCHIVED、VERIFIED阶段均有实际提交/时间/证据；第二编辑提示和第一候选也先持久归档。最终图双路径PNG/研究/检查逐轮全字节SHA256解码通过后计账；6个历史credit提交内的账本completed_cycles与真实VERIFIED SHA/run均再次核对，见[完整回读凭证](../audits/20261128T2028Z-full-readback.json)及[时长/错误/子轮审计](../audits/20261128T2028Z-results.json)。

## 实际修改与未解决项
- #39：原成人大白冠斑→小而含混的细斑，头略灰于暖棕背；实际查看改善。Moreno2008暴雨后湿地幼鸟的斑头/无斑背/湿羽和地面支撑保留，确龄/虹膜/飞行未知，未把推测跌落写成观察事实。
- #40：按原始命名文献307页恢复中间成鸟小的中央下喉褐区，保留白下巴/中央胸与有效暗色腹纵纹。缺少“浅色斑点”不等于无暗纵纹，拒绝错误泛化。幼鸟仍PROVISIONAL DESIGN；喂食记录不证明抓枝/虹膜/羽龄/飞行，整组待修。
- #41：新鲜查看BSG原始幼鸟照片后，将所选年龄未知较大幼鸟虹膜由未核实棕色改黄、冠顶改较素灰褐，保留额部斑驳/已形成翼面/洞内支撑；首次冠斑未去净，二编复查改善。仅该照片阶段支持黄色，非所有幼鸟统一颜色。成鸟红色型过亮翼斑仍未修，整组待修。色型不是性别，洞室不是实测巢。
- #42：成年宽白尾带→较窄连续白带，保留明显白尾端；幼鸟中雏羽阶段/棕色未核实虹膜/支撑不改。发育论文测量模型不能给画面定日龄/首飞日。
- #43：原短腿诊断与长趾分开核对，成年站姿收低，过长裸露白羽腿干改短粗外观；保留长白羽趾面/巨大暗爪/抓枝、近等成年尺度及依亲幼鸟。比例未经定量测量，局部PWL，不是科学验收。
- #44：针对幼鸟卷曲毛线/羊羔绒质感实际编辑两次，并对照新找到原始巢箱研究照片。第一次仍有长卷丝，第二次部分外突丝减少，但肩/身仍有卷团，明确TEXTURE GATE FAILED/NEEDS_REVISION。成年面盘/爪色/尾纹和幼鸟发育翼、枝上双足腹支撑保留；不称修好、不称科学通过。下一轮优先重新设计局部幼鸟材质表达，避免原图上重复泛泛“柔化”；#18/#23旧相似材质问题仍开放，未被本轮回溯修复。

## 研究知识库
[owl-pet/research/SOURCE_INDEX.md](../../research/SOURCE_INDEX.md)已实际增量提交并回读。新增1份原始文献，复用10份既有文献/网页（15既有ID引用）；共16来源ID/16轮内引用，更正/访问与证据边界增量3项（#41幼鸟照片选项、#42同篇论文访问恢复、#43旧URL410与新镜像）。同书不同物种页/同文镜像不算新文献。Commons只读到元数据而原图403的线索未作已核验形态依据，不增加已核验来源数。

新来源 **UROW-BEKMANSUROV-2014-RC29**：Rinur H.Bekmansurov2014，Results of the Action for Attracting Ural Owl into Nestboxes in the North-East of the Republic of Tatarstan in2014,Russia，Raptors Conservation29:52–57，DOI10.19074/1814-8654-2014-29-52-57，[原始PDF](https://docs.sibecocenter.ru/programs/raptors/RC29/RC29.pdf)。实际读52–55原文、55页Fig3A–E照片像素与图注，幼鸟B/C/E分不同阶段，确龄/飞行未知；巢箱铺屑为研究方法，不能泛化天然洞巢。资料支持纹理方向判断，未声称精确显微羽丝复原。第三方整本/照片未上传仓库，仅必要摘要与链接。

复用来源与实际读域：
- #39 CAPO-MIKKOLA-2013 p387/PDF389；CAPO-MORENO-RODRIGUEZ-2008-REREAD原出版PDF92–94/Fig1图注（湿幼鸟）。
- #40 CFPO-ROBBINS-STILES-1999-REREAD原文306–309（诊断/喉部/变异）；MIKKOLA-2013-CFPO-P378 p378/PDF380；CFPO-CADENA-ORTIZ-2022-REREAD Intech84796 section2.19/ref37（仅喂幼鸟）。
- #41 MIKKOLA-2013 p380/PDF382原文及照片；GUPO-BSG-NATURAL-HISTORY-2026（出版日未知，2026是旧ID）原HTML/图注、Guatemalan-Pygmy-Owl.jpg与juvenile_Guatemalan-Pygmy-Owl.jpg实际下载查看。
- #42 SPOT-MIKKOLA-2013 p436/PDF438；SPOT-PANDE-2011原文77–78；SPOT-LUMS-2026机构Description实际阅读，仅成人事实。
- #43 FOW-RASMUSSEN-COLLAR-1998原文43/腿趾诊断（旧avibirds410，原同篇mirror恢复）；FOW-MIKKOLA-2013 p421/PDF423；FOW-JATHAR-2004原报告54–55 GrowthoftheFledgling实际正文阅读，不从未研究前15天编造初生细节。
- #44 UROW-MIKKOLA-2013 p350–351/PDF352–353；UROW-KAZAMA-JBBA-2005-P28-32 JStage原摘要及PDF28–31（Niigata巢箱出巢后枝栖）；另新Bekmansurov如上。

每轮均有针对性外部检索并实际读取相关正文，上传Mikkola当前可访问并实际逐页阅读，但未取代外部研究。规范学名/旧名、阶段/局限、源事实与设计推断见各版本研究记录。

## 回读与总量
证据head c827ff24004c5a48dc81b728a67382657eedbd1e。非截断树9144条。编号PNG/JPG/JPEG原图版本1560→1566；按学名首两段、既有Pseudoscops grammicus→Asio grammicus映射去重，仍207/约定251，新增0。旧1560原图blob全部保留未变，manifest1521行不能替代物种计数。全251权威名录与44差额未逐项完成，未擅自更改范围。待科学校准未结束，历史16组造型确认保持当次范围，无本轮新确认。

#25 cactorum-v6两份远端原图仍可回读解码，2864437bytes/SHA256 729c187af12da587305c0c701c07440464896f5a6ada74431dfa3e7b19616ca1；fd9d70d仍GitHub422 No commit found，不能作为远端成功；已有25不重建。无CLI凭据判断替代connector，未修改其他任务。

## 时长、实际错误与迭代限制
| 版本 | STARTED到首次研究就绪秒 | 生成等待秒 | 追加编辑等待秒 | blob准备+传输+哈希秒 |
|---|---:|---:|---:|---:|
| 39-glaucidium-griseiceps-v8 | 41.9 | 49.7 | 0.0 | 16.8 |
| 40-glaucidium-nubicola-v8 | 43.8 | 37.7 | 0.0 | 17.3 |
| 41-glaucidium-cobanense-v8 | 78.5 | 41.0 | 42.9 | 38.7 |
| 42-athene-brama-v8 | 40.4 | 49.6 | 0.0 | 19.4 |
| 43-athene-blewitti-v8 | 78.2 | 53.7 | 0.0 | 18.9 |
| 44-strix-uralensis-v8 | 127.7 | 49.3 | 45.5 | 36.9 |

生成等待合计280.9秒，追加编辑88.3秒，blob准备/传输/验证148.1秒。阶段墙钟包含编排与可能预读，不是纯CPU/网络耗时；归档起止见每run阶段，不把阶段数当生产轮数。实际错误：初次GitHub contents Transport closed后ref重试成功；四个先猜错物种路径404后以实树更正；#41 REVIEWED提交已成功但首个ref回读旧值，重读ref/commit父节点与消息确认自有提交8b8431a后接续归档，无并发他人成果覆盖或重画；BHL76531仍403；PMC挑战后同篇论文mirror全文恢复；Rasmussen旧URL410后同篇恢复；Commons原图403不采用；RC29网页因20.8MB拒绝、直接下载原PDF并实际查看恢复。#44二次材质修订失败为真实负结果。

经验已增量存入WORKFLOW_LESSONS：区域限定（腿vs趾、浅斑vs暗纵纹）、同种个体照片才支持所选年轻阶段虹膜选项；#41二编局部有效但不是预防保证；#44两次负提示并未有效去卷团，未声称验证成功。尚无平台强制超时遥测、未宣称固定执行时长限制。外部API未接入/部署，分阶段持久化已实际应用。当前未完批次3/6为下一接续点；全251及集中审查未完成。

汇总保存UTC 2026-11-28T20:55:20.081Z（北京时间UTC+8）。
