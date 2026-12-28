# 用你习惯的 Agent 拍一条短片

[看样片](../README.md#从分镜到成片)　·　[豆包工作](../README.md#豆包工作)　·　[Codex](../README.md#codex)　·　[Antigravity](../README.md#antigravity)　·　[豆包版 ZIP](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director-doubao.zip)　·　[通用版 ZIP](https://github.com/heliospanda-design/video-director/raw/refs/heads/main/packages/video-director.zip)

手里只有一个选题，先用下面的指令打磨脚本。想看画面，可以从[即梦](#即梦-agent)、[Lovart](#lovart) 或 [Manus](#manus) 试一镜。已有一盘素材和改稿意见，可以用 [WorkBuddy](#workbuddy)、[ChatGPT](#chatgpt) 或 [OpenClaw](#openclaw) 接着整理。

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
