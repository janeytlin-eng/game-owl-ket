# 2026-11-29 本次六子轮交付 / 20261128T1929Z

本次完成6轮：新增0、修订6种（#33、34、35、36、37、38）；8次实际imagegen调用，其中#33/#36各返修一次。所有最终原图、首次失败候选、完整提示、研究、检查、经验及阶段日志已归档。结果为局部PASS_WITH_LIMITATIONS，科学校准通过0，不新增用户确认。

先接续最早PARTIAL 20261128T1829Z 的3–6/6，旧批次跨触发累计6/6；随后新批次20261128T1929Z完成1–2/6。当前批次2/6，下一子轮3/6，其他未完批次0。不得将旧批次跨触发补齐说成本次在同批完成六轮。lease已释放，未声明后台生产/预计完成时间。

## 原图与真实提交
| 物种版本 | 批次/子轮 | 原图 | VERIFIED提交 | 研究/检查/运行 |
|---|---|---|---|---|
| 33-taenioptynx-brodiei-v8 | 20261128T1829Z · 3/6 | [原图](../../design/concepts/33-taenioptynx-brodiei-v8.png) | [8947899](https://github.com/janeytlin-eng/game-owl-ket/commit/8947899cd28466ab64ea8c50e4c13e4b46c6c7f7) | [研究/完整提示](../../research/species/33-taenioptynx-brodiei-v8.md) · [实际审查](../../research/reviews/33-taenioptynx-brodiei-v8-review.md) · [运行](../runs/20261128T1829Z-cycle3-20261128T1929Z-33-taenioptynx-brodiei-v8.json) |
| 34-glaucidium-hardyi-v8 | 20261128T1829Z · 4/6 | [原图](../../design/concepts/34-glaucidium-hardyi-v8.png) | [90a5e30](https://github.com/janeytlin-eng/game-owl-ket/commit/90a5e30db8c8e2349ba1782ccc43e7402a7983a9) | [研究/完整提示](../../research/species/34-glaucidium-hardyi-v8.md) · [实际审查](../../research/reviews/34-glaucidium-hardyi-v8-review.md) · [运行](../runs/20261128T1829Z-cycle4-20261128T1929Z-34-glaucidium-hardyi-v8.json) |
| 35-glaucidium-jardinii-v8 | 20261128T1829Z · 5/6 | [原图](../../design/concepts/35-glaucidium-jardinii-v8.png) | [db5a7d7](https://github.com/janeytlin-eng/game-owl-ket/commit/db5a7d7def5e0cefb8444f0b0bfa30a6f0d83152) | [研究/完整提示](../../research/species/35-glaucidium-jardinii-v8.md) · [实际审查](../../research/reviews/35-glaucidium-jardinii-v8-review.md) · [运行](../runs/20261128T1829Z-cycle5-20261128T1929Z-35-glaucidium-jardinii-v8.json) |
| 36-glaucidium-bolivianum-v8 | 20261128T1829Z · 6/6 | [原图](../../design/concepts/36-glaucidium-bolivianum-v8.png) | [221768d](https://github.com/janeytlin-eng/game-owl-ket/commit/221768dd488523079e9a2fd4518f4246f1e09e11) | [研究/完整提示](../../research/species/36-glaucidium-bolivianum-v8.md) · [实际审查](../../research/reviews/36-glaucidium-bolivianum-v8-review.md) · [运行](../runs/20261128T1829Z-cycle6-20261128T1929Z-36-glaucidium-bolivianum-v8.json) |
| 37-glaucidium-peruanum-v9 | 20261128T1929Z · 1/6 | [原图](../../design/concepts/37-glaucidium-peruanum-v9.png) | [912aa59](https://github.com/janeytlin-eng/game-owl-ket/commit/912aa59e508ce84bbc7d4e3a2f618772f2ceca1b) | [研究/完整提示](../../research/species/37-glaucidium-peruanum-v9.md) · [实际审查](../../research/reviews/37-glaucidium-peruanum-v9-review.md) · [运行](../runs/20261128T1929Z-cycle1-20261128T1929Z-37-glaucidium-peruanum-v9.json) |
| 38-glaucidium-nana-v8 | 20261128T1929Z · 2/6 | [原图](../../design/concepts/38-glaucidium-nana-v8.png) | [7ab7ec1](https://github.com/janeytlin-eng/game-owl-ket/commit/7ab7ec1dfd614b5d95b181f4aab4bf125f866bb3) | [研究/完整提示](../../research/species/38-glaucidium-nana-v8.md) · [实际审查](../../research/reviews/38-glaucidium-nana-v8-review.md) · [运行](../runs/20261128T1929Z-cycle2-20261128T1929Z-38-glaucidium-nana-v8.json) |

每个运行均记录STARTED、RESEARCH_READY、IMAGE_GENERATED、REVIEWED、ARCHIVED、VERIFIED实际时刻；第二次编辑提示也先增量提交。VERIFIED后的独立credit提交已分别回读历史账本和运行文件，6项匹配，见[完整回读凭证](../audits/20261128T1929Z-full-readback.json)。

## 数量与证据边界
固定证据head 04b8302c430e12b12db57b5e6784fa714db63f3d。非截断树9108条；编号PNG/JPG/JPEG版本1554→1560；按规范学名首两段及已有Pseudoscops grammicus→Asio grammicus映射去重，物种207/约定251，新增0。旧1554原图blob均原样保留，无旧图覆盖或删除。manifest1515行，历史manifest与全树不一一相等，不能以行数算物种。全部当前改动36文件已完整GET、Git blob SHA1比对，PNG实际解码；6轮最终图/研究/检查逐轮验证。两份#25 cactorum-v6远端PNG均2864437字节，SHA256 729c187af12da587305c0c701c07440464896f5a6ada74431dfa3e7b19616ca1，已再次完整读取解码，不重建。fd9d70d仍返回GitHub422 No commit found，不是连接整体不可用。

207是归档学名去重数，不是207种科学验收；科学true记录0。251权威名录与44差额的完整逐项核对仍未完成，范围未擅自变更。本轮未把不确定幼鸟年龄/虹膜/飞行或概念巢内几何变成事实。待修队列还包括此前#23/#18等材质问题，未因本轮局部PWL而关闭；#75/#108等历史问题也未在本轮重验。全清单与集中科学审查未完成，不暂停生产/汇报任务，不改其他自动化。

## 主动研究与索引
[研究知识库 SOURCE_INDEX](../../research/SOURCE_INDEX.md)已增量提交。新增来源0，更正来源0；复用9份去重出版物/网页，对应15个既有来源ID、16次按子轮引用（同书不同物种页、同篇König不同旧ID不算新出版物）。每条本轮记录包含作者/机构、日期、原URL、实际读取页/图、适用阶段、限制和设计推断，并链接版本研究/审查。新发现同一Lin2014论文作者镜像访问失败，未制造新来源条目。
- #33：Lin等2014原发育论文Results/Fig3 caption与图鉴370；56日龄为研究个体，非画面鸟精确年龄。成人蜡膜首次膨大失败，第二次收窄。原文图号正文/图注冲突保留。
- #34：Deville & Ingels2012原始巢观察23–26，实际看24页Figs1/4/5；图鉴390。仅降低成人过橙背色；洞内近全长成幼鸟脚翼仍隐藏，确龄未知。
- #35：König1991原文24/PDF10与图鉴395、Cervantes/Banrep2016原页面；雄鸟强长纹改为较弱斑驳/断纹，保留先前雌腹修订。幼鸟虹膜/年龄未核实。
- #36：König1991原文36–37/PDF22–23、图鉴396、PeruAves正文/年龄性别图注；成鸟喙蜡膜浅绿黄，首次过暗和版本号未更新后再编辑。左喙大部被姿态遮住，不能认证隐藏部分。色型非性别。
- #37：König1991原文57–59、图鉴398–399并看成人照片、Perrocheau2008幼鸟原页面和800×533照片；棕色型成鸟改深土褐，灰幼鸟有照片支持的成形翼尾保留；非记录家庭。
- #38：Ibarra等2015原文繁殖/Fig5caption36、Jiménez & Jaksic1989原文380/Table1、图鉴400成人照片；眼比例局部收敛只是设计推断，幼鸟眼不套用成人缩小规则。雌翼尾方向有样本依据，体重差未显著，非固定站高法则。

资料实际读取和冲突详见物种记录。无第三方整本/原图擅自归档。已实际可访问上传Mikkola guide；不是仅读图鉴即称主动研究。

## 问题—修改—复查与经验
#33及#36两次颜色编辑都出现蜡膜区域/颜色漂移：本轮保存首稿→明确细窄边界→再次编辑→实际查看改善；不声称提示能预防未来所有失败。#35回查两只成鸟发现前次单侧修正遗漏雄鸟，对称检查不等于画成性别差异；#36原文反而要求较强腹侧纹，未机械套用#35规则。#34/#37仅改善选定色型的相对色彩，仍无生物色彩定量校准。#38眼大小是有照片参考的定性设计推断，非测得比例。经验分别落入WORKFLOW_LESSONS，应用/实图结果与未验证泛化明确区分。

## 实测阶段时长与错误
| 版本 | 起始到研究就绪秒 | 首次生成等待秒 | 二次编辑等待秒 | blob准备+传输+验证秒 |
|---|---:|---:|---:|---:|
| 33-taenioptynx-brodiei-v8 | 90.9 | 33.9 | 38.2 | 43.4 |
| 34-glaucidium-hardyi-v8 | 161.9 | 39.9 | 0.0 | 20.9 |
| 35-glaucidium-jardinii-v8 | 65.6 | 39.6 | 0.0 | 20.5 |
| 36-glaucidium-bolivianum-v8 | 26.4 | 35.5 | 43.3 | 40.0 |
| 37-glaucidium-peruanum-v9 | 70.3 | 38.4 | 0.0 | 21.3 |
| 38-glaucidium-nana-v8 | 39.9 | 38.8 | 0.0 | 20.6 |

总首次生成等待226.2秒，二次编辑等待81.6秒，8个blob准备/传输/验证合计166.7秒；非纯网络耗时。研究时长为STARTED到首次RESEARCH_READY的墙钟，包含编排、可能复用前一轮预读，不是纯阅读CPU时间；归档/检查各实际时刻见run与[timing JSON](../audits/20261128T1929Z-results.json)。实际错误：Lin作者镜像503/Timeout；Zobodat网页403但直接PDF成功；Oiseaux图片网页直开失败但直接下载实际查看成功；本地STATUS路径首次误指production子目录后改读已有根STATUS；manifest状态汇总一次输出过量，不影响文件。没有GitHub上传失败，没有平台超时遥测，不声称固定时长限制。分阶段持久化已实际应用，外部API未部署或切换。

汇总保存时间UTC 2026-11-28T19:56:19.789Z（北京时间UTC+8）。
