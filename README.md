# 润泽说 道可道之方言

> 润泽（润泽博士）《道可道》系列读本。《广雅》之后，转读《方言》十三卷：广雅之「广」，大半从这里来——一义之下，四方异名，末系通语。

本期为**一篇一导读**（v0.x 逐卷落盘）：导读五段（篇题、所训、条例、读法、图说），一课双图（纸本＋义理 SVG）＋田字格。

- 站点：https://q1z2q3-debug.github.io/daokedao-fangyan
- 阅读版：`docs/`（Pages 走 main:/docs）
- 母本：`book/`（体例.md、叙.md、chapters.json、13.json、k/NNN.md）
- 底本：四库全书本《方言》十三卷，全文落 `book/src/kanripo-WYG/`（KR1j0006_000–013）；参校戴震《方言疏证》、卢文弨《方言校正》、钱绎《方言笺疏》、王念孙《方言疏证补》
- 构建：`python3 scripts/build_site.py`；字集：`python3 scripts/mkfont.py`；图：`scripts/fig/scene.py`、`fig2.py`、`grid.py`

与《说文》（以形立部）、《尔雅》（以类立篇）、《释名》（以声立训）、《广雅》（以广增类）合为小学五路：形、类、声、广、域——方言正是「域」这一路。


## 安卓离线包

- 直接下载：<https://q1z2q3-debug.github.io/daokedao-fangyan/dl/daokedao-fangyan-v1.0.0.apk>（3.1 MB）
- Release：<https://github.com/q1z2q3-debug/daokedao-fangyan/releases/download/apk-v1.0.0/daokedao-fangyan-v1.0.0.apk>
- 校验：`docs/dl/SHA256SUMS.txt`；签名 `runze-release`（证书 SHA-256 `ab46bead…`），零权限、断网可读。
