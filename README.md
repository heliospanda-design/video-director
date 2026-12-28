# Video Director · 视频导演

把你的 AI Agent 变成视频导演。先看分镜、改台词、定角色、挑声音，也可以先试拍最难的两镜。**等你确认这一版，再做完整视频。**

想做产品演示或界面动画？可以让[编程 Agent](docs/agents.md#编程-agent-安装与调用)直接写代码绘制画面。下面的智能花盆短片就是这样做的。

**[下载豆包版 ZIP](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director-doubao.zip)**　·　**[下载通用版 ZIP](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)**　·　[按平台安装](#选你用的-agent)　·　[编程 Agent 速查](docs/agents.md#编程-agent-安装与调用)　·　[无需安装也能试](#先试一次)　·　[MITNC-1.0](LICENSE)

## 从分镜到成片

**《今天，还要浇水吗？》**　智能花盆概念短片 · 12 秒 · 竖版 · 无声

**这是一支纯代码动画。制作全片无需调用视频生成模型。**

水壶刚抬起来，花盆亮了绿灯。土还湿着，今天不用浇。点一下手机，明早八点再提醒。

<table>
  <tr>
    <th width="71%">开拍前 · 可批注的分镜</th>
    <th width="29%">确认后 · 完整动画</th>
  </tr>
  <tr>
    <td align="center"><a href="examples/preview.png"><img src="examples/preview.png" width="100%" alt="智能花盆审阅页，左侧是关键帧，右侧可以查看动作、字幕、转场并批注"></a></td>
    <td align="center"><a href="https://github.com/heliospanda-design/video-director/raw/refs/heads/main/examples/planter/planter.mp4"><img src="examples/planter/planter.gif" width="100%" alt="12 秒完整动画，从停住水壶、检测湿度到设置明早八点的提醒。点击下载高清 MP4"></a></td>
  </tr>
</table>

**[下载高清 MP4](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/examples/planter/planter.mp4)**　1080 × 1920 · 60 fps　｜　[看三镜脚本](examples/planter/review.json)　｜　[查看审阅页大图](examples/preview.png)

**720 帧是怎么画出来的？** 先用三张关键帧定下构图，再用 JavaScript 控制每一帧的动作。水滴悬在壶嘴，叶片轻晃，花盆上的绿灯变成手机里的提醒开关。浏览器用 Canvas 在本地绘制画面，FFmpeg 把这 720 帧编码为上面的高清 MP4。

[复制一段指令，让编程 Agent 试拍一镜 →](docs/agents.md#用代码试拍一镜)

## 先试一次

下载并解压[通用包](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)，用浏览器打开 [examples/planter/demo.html](examples/planter/demo.html)。这是一个 12 秒的虚构智能花盆广告，三张关键帧都已嵌入，双击即可离线试用，无需安装 Agent 或 Python。

1. 在「脚本」里选镜头 **02.1**，把“土还湿着，今天不用浇。”改成“今天不用浇。”
2. 在「分镜」里看修改后的字幕，写一句批注“绿灯多停一秒”。图里的字会留在原稿状态，下一版再据此更新关键帧。
3. 点「导出意见」或按 **⌘S / Ctrl+S**，得到一份包含原句、新句和镜号的 JSON 文件。把它交回制作对话，就能接着改。

浏览器会尝试暂存修改。换设备或清理缓存前请先导出。示例用无声形式，带对白的项目可以在「音色」里试听并逐人选声。

## 选你用的 Agent

| 你在用 | 怎么开始 | 第一次可以这样试 |
| --- | --- | --- |
| [豆包工作](#豆包工作) | 上传豆包版 ZIP | 先出三镜，第二镜给我两种拍法 |
| [即梦 Agent](docs/agents.md#即梦-agent) | 新建技能，粘贴导演指令 | 定好花盆外观，只试拍水壶停住的一镜 |
| [Lovart](docs/agents.md#lovart) | 用导演指令跑一轮，把满意的流程存为技能 | 先看三张同一画风的关键帧 |
| [Manus](docs/agents.md#manus) | 上传通用包或从 GitHub 导入 | 先做分镜，确认后试一段转场 |
| [腾讯 WorkBuddy](docs/agents.md#workbuddy) | 在「技能」上传通用包 | 从产品资料提炼脚本，逐镜改词 |
| [ChatGPT](docs/agents.md#chatgpt) | 有技能入口就上传，否则粘贴指令 | 先比较两个开场和三句短旁白 |
| [OpenClaw](docs/agents.md#openclaw) | 导入通用包，检查已连接的工具 | 先整理素材，列出还缺哪些镜头 |
| [Codex](#codex) · [Antigravity](#antigravity) | 可共用本地技能目录 | 生成可批注的离线审阅页，再试做动态样片 |
| [Cursor、GitHub Copilot、Cline](docs/agents.md#编程-agent-安装与调用) | 将通用包解压到项目的技能目录 | 让水壶停在半空，先看两秒动画 |
| [TRAE、Qoder、CodeBuddy](docs/agents.md#编程-agent-安装与调用) | 在项目里添加技能 | 用 Canvas 画出水滴和叶片 |
| [OpenCode、Kimi Code CLI、Qwen Code](docs/agents.md#编程-agent-安装与调用) | 按速查表选择路径和命令 | 试做绿灯变成手机开关的转场 |
| [Devin Local、Gemini CLI](docs/agents.md#编程-agent-安装与调用) | 查看 Windsurf 旧目录与 Google 账号说明 | 检查本地环境，导出一小段 MP4 |

**想先试试流程？** [复制导演指令](docs/agents.md#可复制的导演指令)，再发下面的[花盆短片需求](#从一句话开始)。复制指令可以沿用审稿流程，离线审阅页需要包内脚本。各平台的安装入口、出图、试听和成片条件见[使用指南](docs/agents.md)。

### 豆包工作

1. 在电脑上下载 [video-director-doubao.zip](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director-doubao.zip)。保留 ZIP，别选 GitHub 的整个仓库压缩包。
2. 打开豆包工作，或在豆包电脑版进入「工作任务」，打开「插件·技能·伙伴 → 技能 → 添加 → 上传技能」。有些版本显示「技能·连接器·伙伴 → 我的技能 → 新建 → 上传技能」。
3. 选择 ZIP。如果窗口只收文件夹，先把内容解压到名为 `video-director` 的文件夹，选打开就能看到 `SKILL.md` 的那一层。
4. 在已添加的技能里找到「视频导演」或 `video-director`。新建工作任务，发“用视频导演给智能花盆拍一条 12 秒短片。先出三镜脚本，等我改完再画分镜。”

包按[豆包技能开发规范](https://open.doubao.com/document/doubao-developer-guide/skill-development-specification)整理，供个人导入。上传菜单可参考[电脑版操作示例](https://docs.modelflare.dev/zh/guides/clients/doubao-work/)。如果没有上传入口，改用[对话版指令](docs/agents.md#可复制的导演指令)。

### Codex

下文的 `~` 代表你的用户主目录。macOS 可在 Finder 按 **⌘⇧G** 前往目录，Windows 可以在资源管理器地址栏用 `%USERPROFILE%` 代替 `~`。缺少的文件夹可手动新建。

下载[通用包](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)，将内容解压到 `~/.agents/skills/video-director/`。只给一个项目用，就放在项目里的 `.agents/skills/video-director/`。也可以在 macOS、Linux 或 Git Bash 里用 Git 安装含示例影片的完整版。

```bash
git clone https://github.com/heliospanda-design/video-director.git "$HOME/.agents/skills/video-director"
```

安装方式选一种即可。已有同名技能时，先保留自己的修改。新开对话，在技能列表选 `video-director`，或输入 `$video-director 先给我看智能花盆的分镜`。参见 [Codex 技能说明](https://developers.openai.com/codex/skills/)。

### Antigravity

如果已经按上面的方法装在 `~/.agents/skills/video-director/`，本地 Antigravity 可以复用。只给 Antigravity 用时，把[通用包](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)解压到 `~/.gemini/config/skills/video-director/`。确认 `SKILL.md` 直接在这个文件夹内。

在 Antigravity App 输入 `/video-director` 后写下拍摄需求，也可以用自然语言描述任务。远程会话需在远端通过 Plugins → Skills 添加个人技能，或把技能放进关联仓库的 `.agents/skills/`。参见 [Antigravity 技能说明](https://antigravity.google/docs/skills/)。

## 从一句话开始

**产品介绍**　选好技能后，把这段话发给 Agent。

```text
用视频导演做一条 30 秒竖版短片，给第一次养绿植的人看。
主角是会显示土壤湿度的花盆。先让观众看见主人差点重复浇水，
再拍出花盆怎样提醒他。画幅 1080 × 1920，轻松一点。
先给我可批注的分章台词、分镜关键帧、角色图和三版中文旁白试听。
没有对应工具的项目请标为待补。等我确认后再做整片。
```

**改稿**　可以上传意见文件，也可以直接在对话里说。

```text
02.1 按我的批注改。旁白用 B，花盆造型不动。
先做 01.1 到 02.1 的转场样片，其他镜头先别渲染。
```

**做整片**　满意后明确告诉它用哪个版本。

```text
样片的节奏可以，按 v2 和旁白 B 做完整视频。交 MP4 和单独的中文字幕。
```

系列短剧可以沿用上一集的角色和声音。录屏教程可以跳过人物定妆。想一步步确认时，加一句“先只给脚本，等我确认再往下走”。

## 你会收到什么

| 环节 | 可审阅的内容 | 可以怎样改 |
| --- | --- | --- |
| 脚本 | 分章台词、镜号、说话人、预计时长 | 直接改词或通读全稿 |
| 分镜 | 关键帧、动作、界面前后状态、声音与转场 | 逐镜批注，标出看不清或节奏太快的地方 |
| 角色 | 定妆图、表情、服装、道具、出镜方式 | 沿用已有形象，或单独替换一位 |
| 音色 | 每位角色的试听、试读句、品牌读音 | 按角色选，保留其他人的选择 |
| 样片与成片 | 可选的重点片段，确认后的完整视频 | 指定先试哪一段、要哪种画幅及交付格式 |

**只确认选声、勾选审阅项或导出意见都不会启动整片制作。**

## 能做到哪一步

- **只有对话**也能改台词、定时长和写镜头表。缺图就标“待出图”，缺音频就交试读句，保留试听待选项。
- **能读写文件并运行 Python**，就能把已有素材做成离线审阅页。HTML 在聊天软件里打不开时，先下载，再用浏览器打开。
- **做纯代码动画**需要能运行绘制程序、保存画面并编码视频。花盆示例用的是浏览器 Canvas 和 FFmpeg。仓库提供分镜、审阅页和成片，安装包里的 `review.py` 只生成审阅页。拍新片时，动画代码由 Agent 按确认稿编写。
- **要做出带声音的 MP4**，还需要画面素材、录音或配音工具，以及可以剪辑、混音和导出视频的环境。能生成一段视频，不代表能按整条时间线完成剪辑。缺工具时可以[把确认稿交给其他工具续做](docs/agents.md#换工具继续拍)。

两个包都含[制作流程](SKILL.md)、审阅页生成器、花盆分镜示例和原许可，不含模型、音色库、密钥或视频渲染引擎。[完整仓库 ZIP](https://github.com/heliospanda-design/video-director/archive/refs/heads/main.zip) 另含样片、测试和打包脚本。

**验证范围**　花盆样片已在本地渲染并检查成片。两份安装包均已测试解压、生成审阅页和读回批注。各平台的安装与调用方法依据文档整理，尚未逐个客户端实测导入和出片。

## 单独生成审阅页

需要 Python 3.9 或更高版本，只用标准库。在解压后能看到 `SKILL.md` 的目录运行以下命令。

```bash
python3 scripts/review.py examples/planter/review.json -o review.html
```

收到导出的意见文件后，将其另存为 `feedback.json`，再核对所属版本。

```bash
python3 scripts/review.py examples/planter/review.json --feedback feedback.json
```

自制一集可复制 [示例目录](examples/planter/)，替换图片和清单。带声音的清单格式见 [素材与批注说明](references/review.md)。审阅页会嵌入媒体，发出去前请核对每张图、每段声音的分享权限。

维护者可在完整仓库里运行 `python3 scripts/package_skills.py` 重建两个 ZIP，再运行 `python3 -m unittest discover -s tests` 检查示例与安装包。

## 许可

本仓库按 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE) 公开源码，标识为 `LicenseRef-MITNC-1.0`。这是允许广泛使用、包含特定排除条款的源码可用许可，不属于标准 MIT 或 [OSI 定义的开源许可](https://opensource.org/osd)。

第 2 条排除 Anthropic、相关方及为其利益运行的指定系统。第 2(c) 条保留独立用户为自身的非 Anthropic 目的选择工具的权利，同时不向 Anthropic 授予保留、训练或评估该作品的权利。再分发时请保留许可要求的声明与排除条款。具体范围以 [本仓库许可全文](LICENSE) 为准，原文见 [上游存档版本](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE)。
