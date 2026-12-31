# Shadow Garden Fonts · 影实文字

**Midgar Type** 是本项目的字体系列。

《想要成为影之实力者！》同人字体。用英文键盘输入，切换现文字与两种古文字。可用于桌面排版和网页展示。

Unofficial fan-made display fonts inspired by *The Eminence in Shadow*. Type Latin letters and digits to display modern or ancient script.

![Midgar Type 三套字体试排](preview.png)

## 字符对照与书写规则

动画里，同一套符号既能拼写日语罗马音（如 `KEIKOKU`），也能拼写英语（如 `Shadow Garden`）。这套字体主要按英文字母和数字逐个替换字形。输入日语时，请先写成罗马音。

- **现文字**用顶横标记大写。`shadow` 没有顶横，`Shadow` 只有首字母带顶横，`SHADOW` 的六个大写字母则共用一条顶横。
- **古文字**不分大小写。相邻字母的横笔能对齐时，就可以连成一笔。图末用 `KEIKOKU` 对比了连笔前后的写法。

<details>
<summary>展开字符对照长图（A–Z、a–z、0–9、⑩⑪⑫、大写与连笔示例）</summary>

![按输入键逐列对照现文字大小写、古文字Ⅰ与Ⅱ、数字和表盘符号，下方展示顶横与连笔](characters.png)

[查看原尺寸图片](characters.png)

</details>

从字形看，现文字和古文字可能有一定的继承关系。比如两种文字的 A 都保留了向左弯的下钩，数字 0、1、2、3、5、7、8 的写法也很相似。我们猜测，现文字可能省去了古文字中连接字母主体的笔画，又用顶横区分大小写，让单个字母的边界更清楚，读起来也更容易。

## 破译过程与字形重绘

我从动画画面里找出重复出现的符号，再用人名、词组和数字逐个核对读法。下面两期视频记录了我的破译过程。

- [破译过程 · BV1Y94y1j7KL](https://www.bilibili.com/video/BV1Y94y1j7KL/)
- [破译过程 · BV1jqyVzhESv](https://www.bilibili.com/video/BV1jqyVzhESv/)

**数字字形主要取自钟表和怀表。** 现文字以动画钟楼的表盘为主，古文字以《外典》的古代怀表为主。表盘上看不清的地方，再用倒计时、数字特写和社区资料交叉核对。例如现文字的 6 参考第 15 集的「1364」，古代的 11 则取怀表 11 点位置的两条短横。

我把核对后的符号逐笔重绘，统一了笔画粗细和圆角。为了让上下留白更均衡，部分现文字字母参考黄金比例，将上部笔画安排在字高约 38% 的位置。古文字则优先考虑连笔，尽量让相邻字母的横笔对齐。本字体将古今的 0、1、2、3、5、7、8 统一为同一套圆润字形。⑩ 的外圈相同，现文字多一条中横。6 的左斜笔在古文字中与底横断开，在现文字中相连。两套古文字保留不同的 E 写法，便于在同一段文字中比较。

## 试用与安装

打开 [古文字连笔对照](context.html) 可切换样词，在相同字距下对照原字形和连笔效果。

![古文字上下文连笔](context.png)

打开 [字距试排](joins.html) 可比较原始字距与两档收紧效果，并检查现文字的大写顶横。

下载本项目并解压，打开 [index.html](index.html) 即可离线试排，无需安装。桌面使用时，打开 [fonts](fonts) 中的 TTF 文件，点击安装，再在应用里选择字体。

| 字体 | 规则 | 下载 |
| --- | --- | --- |
| Midgar Modern | 大写带顶横，连续大写自动连横 | [TTF](fonts/MidgarModern-Regular.ttf) · [WOFF2](fonts/MidgarModern-Regular.woff2) |
| Midgar Ancient I | 紧排，E 在 D 左上加一撇 | [TTF](fonts/MidgarAncientI-Regular.ttf) · [WOFF2](fonts/MidgarAncientI-Regular.woff2) |
| Midgar Ancient II | 紧排，D 和 E 分别使用独立字形 | [TTF](fonts/MidgarAncientII-Regular.ttf) · [WOFF2](fonts/MidgarAncientII-Regular.woff2) |

试试输入 `Shadow Garden`、`I AM ATOMIC`、`KEIKOKU`、`Delta DEde`、`1364`。

- 覆盖 A–Z、a–z、0–9、空格和 ⑩⑪⑫。输入内容仍是原来的英文和数字，字体只改变显示。中文、标点等由应用的后备字体处理。
- 数字 `0` 在古今文字中都写作小圆环。古文字的 `⑩` 是较大的椭圆环，小字号下两者仍可能看起来相似。`⑩` 是独立的表盘符号，日常输入 `10` 会显示为 `1` 和 `0` 两个字形，通常不会混淆。
- 输入 `10 11 12` 始终逐位排版。独立符号请复制 `⑩ ⑪ ⑫`（U+2469 至 U+246B）。古代怀表的 12 点被花饰遮挡，两套古文字的 ⑫ 有意留空。
- 现文字的顶横连接依赖 OpenType 上下文替换（calt）。请保持字距为 0 并开启上下文替换。部分软件只显示逐字顶横。
- 古文字大小写共用字形。两套均默认启用上下文连笔（calt）。相邻字母有可对齐的横笔时自动接合，空格和数字会断开。关闭 calt 可保留独立字形。古Ⅰ与古Ⅱ是本项目的排版方案，古Ⅰ的撇是人为区分标记。
- v0.1.0 采用重新绘制的圆端笔画，建议用作标题或较大字号。字形和释读仍可能随新样本修订。

## 网页使用

一起复制 midgar.css 和 fonts 目录，保持相对路径。示例使用 WOFF2。

```html
<link rel="stylesheet" href="midgar.css">
<span style="font-family:'Midgar Modern';letter-spacing:0;font-feature-settings:'calt' 1">I AM ATOMIC</span>
```

## 编辑与构建

在项目根目录执行以下命令（建议 Python 3.11，独立虚拟环境）。

```sh
python -m pip install -r requirements.txt
python build.py
```

在 [strokes.py](strokes.py) 修改笔画。每行首字符是输入键，坐标向右、向下递增，字母主体高度约 80 单位。用空格分隔 x y，斜杠分笔，Q 后填写二次曲线控制点与终点，O 后填写椭圆中心和两个半径。古Ⅰ的 E 由 [build.py](build.py) 从 D 派生。构建会覆盖 fonts 中的六个文件并回读检查映射。刷新试排页查看变化。

## 资料与致谢

我们先从动画画面中独立推导出字母对应关系，并发现现文字用顶横标记大写、连续大写共用一条顶横的规律。为了验证独立破译得到的主要结论，我们随后对照 [Shadow Expert Files 02 的社区整理](https://www.reddit.com/r/TheEminenceInShadow/comments/1fnhoyo/shadow_expert_files_02_a_language_sheet_and_some/) 与 [kir 的手写对照表](https://forum.gamer.com.tw/Co.php?bsn=48423&sn=428)，逐项核对了字母对应关系和大写规则。

考虑到字体将公开发布，我们还尽可能搜集了不同来源的样本，把尚有疑问的读法和写法放回动画原帧、钟表和怀表等具体场景中交叉核对。我们希望字体中的每一处推断都尽可能符合原作实际呈现的写法。证据仍不足的地方，我们会注明疑点或暂时留空。

感谢社区资料署名的 Oppaikir、Calann、TheYaoiUnicorn，以及参考表所用字体的作者 Wojtest。

**古代数字的补充与修订。** 对照《外典》中「不可逆の懐中時計」的表盘后，我们认为早期社区整理中的古代数字仍有几处需要补充或修订。《Shadow Expert Files 02》将双横记为古代数字 2，在 10、11、12 三栏则用问号表示字形尚未确认。整理时间较早，当时的整理者可能还没有看到这块怀表的清晰图像。

本项目按怀表上的位置重绘了 2、10、11。2 点的符号右侧向下弯折，底部有一条横线。10 点是空心环。早期表中记作 2 的双横则出现在 11 点。12 点被花饰遮挡，暂时留空。这些对应关系是我们根据这块怀表作出的判断，欢迎提供其他场景中的数字样本进一步核对。

本项目为非官方同人作品，与原作权利方无关联。仓库不包含动画截图、社区原图或第三方字体文件。欢迎提交更正，请注明集数、时间点或公开出处。

## 欢迎补充与制作变体

欢迎在 [Issues](https://github.com/minger-hsxz/Shadow-Garden-Fonts/issues) 补充新符号、纠正读法，或提供古代 12 的清晰样本。请尽量附上集数、时间点或公开出处，以及你判断读法的依据。

也欢迎基于笔画源文件做自己的变体，例如方笔版、手写版或不同的连笔方案。可以直接 Fork，或提交 Pull Request 并附上试排图。发布变体时建议使用独立的字体家族名，方便大家同时安装比较。

## 许可

本项目新绘字体及笔画源文件 strokes.py 使用 [SIL OFL 1.1](OFL.txt)。构建脚本、示例页面与样式使用 [MIT](LICENSE-MIT)。许可仅适用于项目作者有权许可的贡献，不涵盖原作、商标及第三方资料。
