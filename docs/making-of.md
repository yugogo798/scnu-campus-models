# 我怎样和 AI 一起搭建两座校园

[返回模型与下载](../README.md)

我最常用来检查模型的方法，是从自己熟悉的一条路出发。站在石牌正门看过去，左、右两边应该各有一处生命科学学院的入口。再往前走，哪个路口能看到图书馆，哪几棵树会遮住招牌，都能拿来检验模型。把这种观察告诉 AI，比单说「再真实一点」更容易改对。

## 我用的工具和套餐

| 工具 | 我用它做的事 |
|---|---|
| ChatGPT | 整理照片线索、分解建模目标、把试玩反馈改写成验收清单 |
| Codex | 在项目中读写 Python 和 JavaScript，运行生成脚本、构建网页、检查渲染结果 |
| ChatGPT Plus | 我制作项目时订阅的套餐。本次整理使用 GPT-6，早期各轮未逐次记录型号 |
| Python、NumPy、Shapely、Matplotlib | 建筑轮廓处理、网格生成、字形轮廓和尺寸计算 |
| Three.js、Canvas、esbuild | 绘制材质、组合楼群、在浏览器中预览和导出 |
| Playwright、glTF Validator | 从固定机位检查场景，并校验导出的文件 |

### 怎样按我的方式开始

1. 登录 [ChatGPT](https://chatgpt.com/)。如果希望使用与我相同的套餐，在头像菜单里选择 **Upgrade Plan（升级套餐）**，再选择 **Get Plus**，核对页面的价格及续订条款。已有 Plus 可以直接进入下一步。参见 [ChatGPT Plus 官方说明](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus)。
2. 按 [Codex 快速入门](https://developers.openai.com/codex/quickstart/) 打开 Codex，选择用同一个 ChatGPT 账号登录，打开本地项目文件夹。我使用的是 ChatGPT 登录方式。模型和额度会调整，可查看 [Codex 与 ChatGPT 套餐](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)。
3. 建一个只放校园资料和模型代码的工作目录。先给出一张带北向的总图、一栋楼的正面与侧面参考，再说明从哪条路看过去。把参考照片和准备发布的文件分开保存。
4. 第一次先做一栋教学楼和相邻道路，确认能打开、能看清招牌，再扩到同一街区和下一座校园。下载现有模型、在本机预览和自行改代码都不需要 AI 套餐。

## 五轮提示词

以下是按这次制作经验重写的示例，可以将楼名和图片换成自己的资料。每一轮都附了我会检查的地方。

### 01　先定路，再放楼

> 根据我给的平面图和入口照片，先做一张北向朝上的简图。标清正门、教学主轴、湖、操场和宿舍区。把每栋楼的入口画成小箭头。按相邻关系摆放，标出和道路重叠的轮廓。没有资料的高度先列为估计值。

我把石牌道路和一部分建筑轮廓放进局部坐标系。建筑轮廓需要闭合，门口到步道之间留出明确的空间。看 [geometry.json](../shipai-source/geometry.json)、[layout.py](../shipai-source/layout.py) 和 [grounds.py](../shipai-source/grounds.py)。大学城在 [townPlan.js](../src/townPlan.js) 中维护另一套布局，两个校区的坐标不能直接相加。

### 02　从一张正面照提取建筑特征

> 请把石牌图书馆拆成两侧连续拱廊、中央门厅、圆窗、弧形雨篷、台阶六部分。先做轮廓，再补竖向分格和窗带。把「图书馆」三个字各自放在圆弧的切面上，检查左右两字有没有悬空或陷进立面。

基础体量由 [architecture.py](../shipai-source/architecture.py) 等脚本生成。运行时的三块字牌在 [scene.js](../src/scene.js) 的 `libraryCourt` 中。字牌的中心沿椭圆排列，角度随位置变化。检查时除了正视，还要向左右各转一点。

![思想者、乔木与图书馆，重新打开 GLB 后的截图](library.jpg)

### 03　以同学的反馈为准，逐处复查

> 把思想者转向图书馆，保留底座的位置和题字。旁边两棵树要高过雕塑。从雕塑背后朝图书馆、从门口反向望向雕塑，各给一张同机位的修改前后对照。不要移动无关楼宇。

只转上方的雕塑几何，避免底座跟着掉头。实际实现见 `faceLibrary`。我也会专门核对「陶园旁边新增楼体」「地科院前的四块石头」这一类具体反馈。参照资料有时代差异时，先保留可调整的参数。

### 04　给大学城留出自己的轮廓

> 按大学城平面图摆放砚湖和文科楼。把架空连廊做成有厚度的几何，从湖对岸可以望见底部的空隙。音乐厅用圆形体量，体育馆要能看见起伏屋面和外露桁架。分别提供湖岸视角、入口视角和高空俯视图。

在 [townArchitecture.js](../src/townArchitecture.js) 中，`connectingWalks`、`concert`、`sportsHall` 和 `library` 分别处理不同构件。窗格和树木重复次数多，浏览器预览用实例绘制来减少绘制调用。

![大学城砚湖和文科楼](lake.jpg)

### 05　交付前做一次独立检查

> 给两个校区各导出一个 GLB。把贴图嵌入文件，保留实例颜色，静态格式无法表达的动态水面换成静态材质。不连接游戏服务，重新打开每个文件，核对招牌、树木、门厅和楼间距。列出丢失的效果和校验结果。

[export.js](../src/export.js) 把实例的矩阵和颜色写入常规顶点数据。这次两个文件均经 glTF Validator 校验，错误及警告均为 0，并使用 Three.js GLTFLoader 在独立场景重新载入。实际渲染时，不同软件的光照、文字抗锯齿和材质显示会有些差异。

## 修改与重建

### 修改浏览器版

只查看时直接使用已构建的 `viewer.js`。需要改源文件时，先安装 Node.js 和 npm，在解压后的项目根目录运行以下命令。

```sh
npm ci
npm run build
python -m http.server 8000 --bind 127.0.0.1
```

例如把 [src/viewer.js](../src/viewer.js) 中图书馆视角的相机坐标从 `[189,3,465]` 换成 `[189,5,471]`，保留目标点，重新运行 `npm run build`，刷新 [本机页面](http://127.0.0.1:8000/)，就能比较后退并抬高后的视角。改动模型后选择对应校区，点击「导出 GLB」另存结果。导出使用当前完整场景，镜头位置不影响导出范围。

### 重建石牌基础模型

原项目在 Windows、Python 3.11 环境下运行。进入仓库根目录，建议在独立 Python 环境中运行以下命令。

```sh
python -m pip install -r shipai-source/requirements.txt
python -B shipai-source/build.py ../build
```

脚本会先进入 `shipai-source`，上面的命令会生成仓库根目录下的 `build/shipai.glb`。默认读取 Windows 字体目录。其他系统或缺少对应字体时，请先把环境变量 `SCNU_FONT` 和 `SCNU_SIGN_FONT` 指向本机可用的中文 TrueType 字体文件，并使用绝对路径。仓库已提供 `exterior.jpg` 和 `leaf.png`，普通重建无需运行 `finish.cjs`。这个可选的贴图生成脚本依赖 `@napi-rs/canvas`，若单独运行会重写两张图集，未放入自备的 `scnu-crest.png` 时会留空相应图块。

基础脚本本次重建记录为 174 条建筑记录、2,904 棵树和 1,091,041 个三角形。这里的统计对应基础生成阶段，楼栋层数大多为估算。网页使用 `assets/` 里已准备好的压缩几何，另由 JavaScript 加入石牌图书馆新字牌、湖心岛等细节。运行 Python 脚本不会自动替换网页资源。直接下载两个 ZIP 可以拿到带这些调整的成品。

## 模型边界

两座校园均以室外游览为目标。数据是分批整理的，部分新楼、道路及门牌仍可能与当前校内情况不同。若发现问题，欢迎在仓库议题中写明校区、地标、观察方向和相邻建筑。请只提供自己可以公开的资料，并避开人脸、车牌和个人信息。

石牌部分地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。详见[资料与许可](../CREDITS.md)。

