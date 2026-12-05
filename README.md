# 主日34 · 救赎我们的神要我们单单属于祂

2026-12-05 · v1.0.0 · GTser

| 公开入口 | 链接 |
| --- | --- |
| GitHub Pages | https://08-ser-gt-je-personal-20261003.github.io/lord-day34-belong-to-god-20261205-v1-GTser/ |
| Surge | https://lord-day34-belong-to-god-20261205-v1-gtser.surge.sh/ |
| 独立源文件仓库 | https://github.com/08-Ser-GT-Je-Personal-20261003/lord-day34-belong-to-god-20261205-v1-GTser |

## 内容

按用户给定的三点撰写原创欧陆改革宗讲章：不安的心制造偶像、偶像夺取神的荣耀、中保领罪人归向神。包含出32:1–35完整读经，主日34问92–95原文，真实背景与年代边界，逐段释经、摩西与基督对照、四条神学脉络、24组讨论答案、8题互动自测、救赎历史动画、示意地图、思维导图、复习进度与本机朗读。

三经有独立的干净阅读／背诵页，并有深度对照；六份认信全部232条可在原典库阅读。讲解与逐字原文分开。无外部字体、图块、统计脚本、数据库或运行时框架。

题目中“袍”按上下文校作“祂”；末尾诗歌标点按“韵诗第1篇、圣诗第9首”整理。圣诗10按要求唱两遍，其余次序保留；未猜补诗本歌词、曲名或录音。

## 构建与维护

安装构建依赖：`python -m pip install -r requirements.txt`。

- `python build.py`：使用本地原文与已通过的核验记录构建五个HTML页面。
- `python build.py --verify-live`：从CCI重新核对全部232条原文，任一文字不一致即停止。
- `python qa/fetch_scripture.py`：重新取得公版CUVS出埃及记32章完整35节；只去掉排版空格。
- `python qa/verify.py`：检查原文一致性、完整性、站内链接与资源。
- `python -m http.server 4194 -d dist`：本地预览。
- `python qa/verify_public.py`：检查两个公开站点的所有文件与本地发布目录一致，保存`deployment.json`。

正文在`content.html`；讨论及互动在`learning.json`；经文在`scripture.json`；原典在`confessions.json`；视觉样式、交互与原创SVG在`dist/`。修改内容后先构建、检查，再提交；GitHub Actions发布`dist/`至Pages。Surge发布同一目录。不得把账号凭据或Surge生成的`dist/CNAME`提交到仓库。

## 原文与引用

六份认信采用CCI网站2026-10-17的中文快照，2026-12-05重新获取其全部155个来源页面，232条全部匹配。词语、标点、编号与附经保留，仅版面空白不计入在线比较。来源、散列与核验范围见`dist/source-verification.json`。不添加别的译本所收录而CCI未独立收录的多特结语。

原典译文权利归相应权利人；讲章、教学概述、讨论、地图与SVG为本项目原创内容。信条仍服从圣经，不替代圣经。历史与释经依据见网站第十四部分；地图为区域示意，未宣称确定具体出埃及路线或西奈山位置。

## 核验与版本

静态、浏览器响应式、交互与公开部署核验分开记录于`qa/`与`deployment.json`。宽表与地图在自身容器滚动，不使整页溢出。浏览器视口测试不能等同于实测所有实体设备。本机语音与物理打印效果依设备而异，不冒称全部实测。

版本标签：`v1.0.0`。本仓库独立于之前的主日28、29、30项目；构建不依赖它们的本地文件。
