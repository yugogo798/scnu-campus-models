# 华师 Online · 华南师范大学双校区建筑模型

从石牌正门看向一课，沿图书馆前的台阶走到思想者身边。切换到大学城，再从砚湖看向文科楼的连廊。这里收录了我为 **华师 Online** 搭建的两套室外场景，以及我和 ChatGPT / Codex 一起打磨这些建筑的过程。

| 石牌校区 · 正门中轴 | 大学城校区 · 体育馆 |
|:--|:--|
| ![石牌正门、两侧建筑与中轴线](docs/shipai.jpg) | ![大学城体育馆的拱形屋盖与桁架](docs/town.jpg) |

## 下载模型

[查看 v1.0.0 发布页](https://github.com/yujunjin798-cell/scnu-campus-models/releases/tag/v1.0.0) · [阅读 AI 制作笔记](docs/making-of.md)

| 选一个校区 | ZIP 大小 | 解压后的文件 | 可以看到 |
|:--|--:|:--|:--|
| [下载石牌校区](https://github.com/yujunjin798-cell/scnu-campus-models/releases/download/v1.0.0/scnu-shipai.zip) | 约 18.3 MiB | `scnu-shipai.glb` | 正门、一课、图书馆、思想者、湖心岛、宿舍与西区街景 |
| [下载大学城校区](https://github.com/yujunjin798-cell/scnu-campus-models/releases/download/v1.0.0/scnu-university-town.zip) | 约 6.3 MiB | `scnu-university-town.glb` | 砚湖、文理科楼群、图书馆、音乐厅、体育馆与连廊 |

每个 ZIP 内都有一份 GLB，贴图已嵌入。解压后，在 Blender 中选择 **文件 → 导入 → glTF 2.0**，选中对应的 GLB，再切换到「材质预览」。如果刚导入只能看到场景一角，在三维视图按 Home 查看整体，并适当增大视图裁剪终点。两个校区各有自己的局部原点，建议分场景打开。

**只想看看校园**，可以[下载整个仓库](https://github.com/yujunjin798-cell/scnu-campus-models/archive/refs/heads/main.zip)，解压后按下面的步骤打开浏览器预览。查看模型无需订阅 AI 服务。

## 在电脑上看校园

电脑有 Python 3 和支持 WebGL 2 的新版浏览器即可。打开包含 `index.html` 的目录，在终端运行以下命令。

```sh
python -m http.server 8000 --bind 127.0.0.1
```

用浏览器访问 [本机图集](http://127.0.0.1:8000/)。Windows 可把 `python` 换成 `py`，macOS / Linux 可用 `python3`。结束时回到终端按 Ctrl+C。网页需要通过 HTTP 读取压缩几何数据，直接双击 HTML 会遇到浏览器的本地文件限制。

- 右上角切换校区，底部选择地标。两个校区共 13 个预设视角。
- 鼠标左键拖动旋转，右键平移，滚轮缩放，双击画面回到当前地标的初始视角。
- 点击「导出 GLB」可以重新生成整个当前校区。网页里的砚湖使用着色器，导出后显示为静态水面。树木、窗格等重复构件已展开，方便不同软件读取。部分网格按空间和材质合并，无法按楼名逐栋拆开。

## 我是怎么做的

**我使用了 ChatGPT / Codex，订阅的是 ChatGPT Plus。本次整理使用 GPT-6。** 早期每轮建模使用的具体型号没有完整记录。我负责选择参照物、指出校园里不对劲的地方、试玩验收。AI 帮我把这些观察写成可以反复运行的几何生成、场景渲染和检查代码。

1. **先把路走通。** 石牌以 OpenStreetMap 的校园边界、道路和部分楼栋轮廓为基础，大学城先参考校区平面图确认分区。我先检查从校门到教学区的路径，再调整压到道路的楼栋，确定两侧各是哪栋楼、入口朝哪里。
2. **把照片拆成能量出来的特征。** 例如石牌图书馆，我会标出两侧拱廊、入口的圆窗、向外凸的弧形门厅和台阶。让 Codex 用 Python、Shapely、NumPy 生成石牌基础网格，再用 Three.js 添加招牌和景观。大学城的建筑主要在 JavaScript 中按楼体、窗带、屋盖和连廊逐层组装。
3. **把反馈落实到具体的视角。** 有同学提醒我，石牌图书馆正门少了三个字，思想者应该面向图书馆，旁边的树要更高。我将「图」「书」「馆」分开，沿弧面逐字调整朝向。调整雕塑后，从背后看过去，能同时看到树冠、雕塑和图书馆正门。
4. **用不同距离复查。** 从俯视画面看道路、湖岸和楼间距，从行人高度看门牌和入口。我把大学城音乐厅的圆形体量、体育馆起伏的屋顶和砚湖边的架空连廊单独做成了可调整的构件。
5. **整理成能带走的模型。** 浏览器里用实例绘制重复的树木和窗格。导出时将每个实例的位移、方向、尺寸和颜色写入网格，把材质与贴图放进 GLB，再重新导入核对中文标牌和建筑轮廓。

| 石牌 · 从思想者回望图书馆 | 大学城 · 砚湖与文科楼 |
|:--|:--|
| ![从导出的石牌 GLB 重新加载的思想者及图书馆](docs/library.jpg) | ![砚湖边文科楼的连廊](docs/lake.jpg) |

更多细节见 [从参考图到校园模型的制作笔记](docs/making-of.md)，包括我的订阅步骤、可复用的提示词、对应源码和重建命令。

## 想改模型，从哪里开始

| 想改的内容 | 文件 |
|:--|:--|
| 石牌楼栋轮廓、入口和基础几何 | [shipai-source](shipai-source/) |
| 石牌图书馆弧形门牌、思想者朝向和树高 | [src/scene.js](src/scene.js) |
| 石牌院牌、湖心岛和灌木 | [src/campus.js](src/campus.js) |
| 大学城地块、楼位、道路与湖岸 | [src/townPlan.js](src/townPlan.js) |
| 大学城音乐厅、体育馆、图书馆和连廊 | [src/townArchitecture.js](src/townArchitecture.js) |
| 预设机位、浏览器交互、模型打包 | [预览](src/viewer.js) · [导出](src/export.js) |

本仓库是个人制作的校园室外模型集，未包含游戏的登录、联机服务、玩家数据及室内剧情。建筑与景观为近似还原，实际用途和尺寸以校园现状为准。

石牌部分地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。大学城布局参考[学校平面图](https://pd.scnu.edu.cn/a/20141114/78.html)。其他资料及使用范围见 [来源与许可](CREDITS.md) 和 [Three.js 许可](THREE-LICENSE.txt)。

