# 用你习惯的 Agent 拍一条短片

[看样片](../README.md#从分镜到成片)　·　[豆包工作](../README.md#豆包工作)　·　[Codex](../README.md#codex)　·　[Antigravity](../README.md#antigravity)　·　[编程 Agent 速查](#编程-agent-安装与调用)　·　[豆包版 ZIP](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director-doubao.zip)　·　[通用版 ZIP](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)

手里只有一个选题，先用下面的指令打磨脚本。想看画面，可以从[即梦](#即梦-agent)、[Lovart](#lovart) 或 [Manus](#manus) 试一镜。已有一盘素材和改稿意见，可以用 [WorkBuddy](#workbuddy)、[ChatGPT](#chatgpt) 或 [OpenClaw](#openclaw) 接着整理。想直接写代码画动画，可以从[两秒试拍](#用代码试拍一镜)开始。

## 可复制的导演指令

适合直接对话、手动新建技能，或工作区没有开放上传的情况。把这段复制过去，再补一句你的选题。

```text
请当我的视频导演。先弄清观众是谁、看完要记住什么，沿用我已确认的风格和素材。
先交分章台词，再按同一组镜号交分镜、角色定妆和音色试听。每镜写清起止秒数、
人物动作、镜头运动、屏幕字、对白和转场。我只要求其中一步时，做到那一步就停。
能出图就给关键帧。选新声音时，让三种声音读同一句话，专名单独试读。
做不了的地方标“待补”，把可以交给其他工具继续做的内容按镜号列好。
保留版本和镜号。我只改一处时，其余沿用。选声、批注和认可风格只确认对应项目。
我说先试一镜，就只做这一镜。等我明确同意按哪一版做完整视频，再制作和导出。
```

**试一个 12 秒的无声广告**

```text
智能花盆，给第一次养绿植的人看，竖版 9:16。
水壶差点浇下去，花盆亮起绿灯，主人改成设置明早的提醒。
三镜讲完，先给我脚本和分镜。重点看看第二镜的绿灯怎么接到手机界面。
```

看第一轮有没有三个稳定的镜号，再回一句“只改第二镜，把字幕改成『今天不用浇』，另外两镜别动”。可以靠这个小改动检查 Agent 能不能接着同一版工作。只粘贴指令时，改词和批注都留在对话里。要使用离线审阅页，请下载包内的[生成脚本和模板](../README.md#单独生成审阅页)。

## 即梦 Agent

1. 在「管理技能」里点「新建技能」，手动填写名称“视频导演”和描述“先审短片脚本与分镜，逐镜确认后再制作”。
2. 把[导演指令](#可复制的导演指令)粘到技能内容，保存。也可以用「用 Agent 创建技能」把这段话整理成自己的技能。
3. 新开创作时选中它，上传产品参考图并发出选题。分镜满意后说“只试拍第二镜，把绿灯位置和亮起速度拍清楚，别生成其余镜头”。

这种方式使用即梦自己的创作工具。请在界面中核对模型支持的参考图、时长和消耗，逐镜确认外观是否一致。参见[即梦 Agent 使用指南](https://jimeng.jianying.com/tutorials/agent-guide)。

## Lovart

1. 打开 Thinking Mode，发[导演指令](#可复制的导演指令)、选题和可用的视觉参考，先做一轮分镜。“同一个花盆，三张图的盆沿、灯位和房间光线保持一致。”
2. 这一轮满意后，在输入框打开 Skill Book → Create a Skill，把流程存入 My Skills。保存前检查示例里有没有只属于本项目的素材。
3. 新项目从 Skill Book 里选它，再给新的产品图。检查角色和产品的一致性后，再要求一小段动态样片。

这里保存的是 Lovart 从对话中整理的流程。即梦和 Lovart 这两种做法都不要求导入仓库 ZIP，也不会自动装上 Python 脚本。参见 [Lovart 自定义技能说明](https://www.lovart.ai/zh/docs/how-to-prompt/agent-skills)。

## Manus

在 Skills → + Add 选 Upload a skill 上传[通用包](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)，或选 Import from GitHub，粘贴下方地址并导入。在聊天框输入 `/`，从列表选 `video-director`。

```text
https://github.com/heliospanda-design/video-director
```

先让它“把三镜脚本和手里已有的产品图对齐，标出缺的素材”。如果当前任务有视频工具，确认分镜后先试一镜，再检查字幕、声音和剪辑轨道。注意生成额度及可用的编辑功能。参见 [Manus 技能导入](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus)和[视频制作说明](https://manus.im/features/video)。

## WorkBuddy

打开「技能 → 添加技能 → 上传技能」，选择[通用包](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)。如果文件选择器要求文件夹，就选解压后直接包含 `SKILL.md` 的 `video-director` 目录。在新任务中选用该技能或直接点名。

可以说“用 video-director 把这份产品说明做成 30 秒脚本，卖点只从我给的资料里提取。先标出每镜要用的素材。”要生成审阅页，需能读取授权的素材目录并执行脚本。需要视频时再看当前版本有没有开放创意设计工具。参见 [WorkBuddy 技能管理](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)和[版本说明](https://www.codebuddy.cn/docs/workbuddy/Changelog)。

## ChatGPT

如果工作区有「插件 → 技能 → 添加 → 从电脑上传」，按页面允许的格式选择[通用包](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)或解压后的技能目录。通过检查并启用后，在对话里输入 `@` 选择技能，或直接说“请用 video-director 审这版分镜，给我两个更清楚的开场”。

技能上传受账户、工作区设置和文件扫描结果影响。没有入口或不支持这个文件类型时，可以使用[对话版指令](#可复制的导演指令)。图片、音频和可下载文件以当前对话里能实际调用的工具为准。参见 [ChatGPT 技能帮助](https://help.openai.com/zh-hans-cn/articles/20001066-skills-in-chatgpt)和[调用方式](https://learn.chatgpt.com/docs/build-skills)。

## OpenClaw

在 Plugins → Skills → My skills 导入[通用包](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)。也可将包解压到运行 OpenClaw 的工作区下的 `skills/video-director/`，确认该目录直接包含 `SKILL.md`。新开对话后说“用 video-director 排一下这三张产品图的镜头顺序。先列出当前能用的画面、声音和视频工具，不生成付费素材”。

如果 Agent 在另一台机器上运行，它需要能访问那里的素材。配置可用的视频服务后才会出现 `video_generate`，生成片段后还要单独核对整片剪辑、混音和导出。参见 [OpenClaw 技能说明](https://docs.openclaw.ai/tools/skills)和[视频工具说明](https://docs.openclaw.ai/tools/video-generation)。

## 编程 Agent 安装与调用

想用代码拍出[智能花盆](../README.md#从分镜到成片)这样的短片，可以从自己常用的编辑器或命令行开始。先用一镜检查能否渲染，再决定怎么做整片。

1. 下载[通用版 ZIP](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)。打开你的短片项目，按下表选一行，在项目根目录下创建对应文件夹。
2. 把 ZIP **里面的内容**解压进去。以 Cursor 为例，最终路径是 `.cursor/skills/video-director/SKILL.md`。保留同级的 `scripts/`、`assets/`、`references/`、`examples/` 和 `LICENSE`，避免多套一层文件夹。
3. 在这个项目里新开对话，按右栏调用技能，接着发[试拍需求](#用代码试拍一镜)。只想试用时，无需把文件提交到远程仓库。

下面列出各工具的一种项目级安装方式。点击名称可查官方文档。

| 编程 Agent | 通用包解压到项目中的哪个目录 | 怎么调用 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/video-director/` | 输入 `$video-director` 或在技能列表中选择 |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/video-director/` | 在 App 或交互式 CLI 里输入 `/video-director` |
| [Cursor](https://cursor.com/docs/skills) | `.cursor/skills/video-director/` | 在 Agent 对话里输入 `/`，选择 `video-director` |
| [GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills)（VS Code） | `.github/skills/video-director/` | 在 Copilot 聊天框输入 `/`，选择 `video-director` |
| [TRAE IDE](https://docs.trae.cn/ide_skills?lang=zh) | `.trae/skills/video-director/` | 在「设置 → 技能与命令」确认已启用，输入 `/video-director` |
| [Qoder](https://docs.qoder.com/zh/extensions/skills) | `.qoder/skills/video-director/` | 输入 `/video-director` |
| [腾讯 CodeBuddy IDE](https://www.codebuddy.cn/docs/ide/Features/Skills) · [CLI](https://www.codebuddy.cn/docs/cli/skills) | `.codebuddy/skills/video-director/` | 在 IDE 里说“用 video-director 做分镜”，CLI 可输入 `/video-director` |
| [Cline](https://docs.cline.bot/customization/skills) | `.cline/skills/video-director/` | 在 Skills 里确认启用，输入 `/video-director` |
| [Devin Local](https://docs.devin.ai/desktop/devin-local/customizations) | `.devin/skills/video-director/` | 输入 `/video-director`。沿用 Windsurf 项目时也能读取 `.windsurf/skills/` |
| [OpenCode](https://opencode.ai/docs/skills) | `.opencode/skills/video-director/` | 在提示词中输入 `@video-director`，当前 Agent 需有使用技能的权限 |
| [Kimi Code CLI](https://moonshotai.github.io/kimi-cli/en/customization/skills.html) | `.kimi/skills/video-director/` | 输入 `/skill:video-director`，后面接任务 |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | `.qwen/skills/video-director/` | 输入 `/video-director`。单独输入 `/skills` 可查看技能列表 |
| [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/)（已有可用环境） | `.gemini/skills/video-director/` | 用 `/skills reload` 刷新，`/skills list` 检查，再说“请用 video-director 做分镜” |

- **同时用多个工具**时，Codex、Antigravity、Cursor 的 Agent 窗口、TRAE IDE、OpenCode 和 Qwen Code 都能读取项目下的 `.agents/skills/video-director/`。已有一份可用副本就不必重复安装。使用远程会话时，技能、素材和渲染程序都要能从实际运行任务的环境访问。
- **用 Google 个人账号的读者**可直接看 [Antigravity 安装方法](../README.md#antigravity)。Google 已调整部分个人账号访问 Gemini CLI 的方式，适用范围见[官方说明](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals?hl=en)。

## 用代码试拍一镜

先按上表选好技能，再复制这段话。可以用你自己的产品替换花盆。

```text
做一条 12 秒、9:16 的智能花盆无声短片。水壶差点浇下去，绿灯亮起，
主人看到土壤还湿，把手机提醒改到明早八点。
请用 JavaScript 和 Canvas 绘制物体、文字和动画，最后用 FFmpeg 编码。
不调用视频生成模型。先检查当前环境能否运行绘制程序、编码并交付 MP4。
这一轮只给三镜脚本、关键帧和转场设计，标清秒数，等我确认。
```

对分镜满意后，再发第二条。

```text
先只试第一镜的两秒。壶嘴逐渐倾斜，水滴拉长，快落下时手收住，
水滴轻轻晃两下。导出 540 × 960、30 fps 的无声 MP4，附上动画源码。
先让我看动作，其他镜头等我确认。
```

能拿到可播放的片段后，再决定是否按确认稿制作全片。首页高清版是 1080 × 1920、60 fps，12 秒共 720 帧。试拍用较小画幅，方便快速改动作。

**只有脚本或 HTML 时**，先检查 Agent 有没有执行命令、启动绘制程序、写入文件和传回成片的权限。只能写代码时，让它交付绘制源码、依赖和本地运行步骤。安装包提供审稿工具，不包含花盆短片的渲染工程。

## 换工具继续拍

没有配音、视频或剪辑工具时，先要一份能带走的制作清单。把它和已授权的实际素材一起交给接手方。换设备后，本机路径通常无法直接使用。

```text
把当前稿整理为一份可复制的交接表，写清片名、版本、画幅、总时长和已确认范围。
逐镜列出时间码、参考图文件名、起止动作、镜头、台词、音色、字幕、转场和待补项。
另列出要带走的素材、试听文件和最新批注。先只交表，不执行生成。
```

例如，接手方拿到花盆的三镜脚本和参考图后，可以收到这样一个试拍任务。

> 沿用 v1.0 的画风，只试第二镜。绿灯亮起后停半拍，字幕用“今天不用浇”。镜尾留出接手机画面的时间。交一段可播放的无声竖版样片，其余镜头等我确认。

[回到首页](../README.md)　·　[素材和批注格式](../references/review.md)　·　[MITNC-1.0 许可](../LICENSE)
