# Video Director · 视频导演

给 Codex 的视频制作 Skill。先看分镜、改台词、定角色、挑声音，确认后再做成片。你也可以只改一句话，或者先试拍最难的两镜。

[安装到 Codex](#安装到-codex) · [下载仓库 ZIP](https://github.com/heliospanda-design/video-director/archive/refs/heads/main.zip) · [试用审阅页](#先试一次) · [制作流程](SKILL.md) · [MITNC-1.0 许可](LICENSE)

## 从分镜到成片

**《今天，还要浇水吗？》**　智能花盆概念短片 · 12 秒 · 竖版 · 无声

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

这支短片沿用示例的三张关键帧，用 Canvas 逐帧绘制水滴、叶片和手机交互，再用 FFmpeg 合成。你可以对照第二镜，看看花盆的绿灯怎样接到手机上的提醒开关。

## 先试一次

下载并解压仓库，用浏览器打开 [examples/planter/demo.html](examples/planter/demo.html)。这是一个 12 秒的虚构智能花盆广告，三张关键帧都已嵌入，双击即可离线试用，无需安装 Codex 或 Python。

1. 在「脚本」里选镜头 **02.1**，把“土还湿着，今天不用浇。”改成“今天不用浇。”
2. 在「分镜」里看修改后的字幕，写一句批注“绿灯多停一秒”。图里的字会留在原稿状态，下一版再据此更新关键帧。
3. 点「导出意见」或按 **⌘S / Ctrl+S**，得到一份包含原句、新句和镜号的 JSON 文件。把它交回制作对话，就能接着改。

浏览器会尝试暂存修改。换设备或清理缓存前请先导出。示例用无声形式，带对白的项目可以在「音色」里试听并逐人选声。

## 安装到 Codex

装过同名 Skill 的用户，请先保留自己的版本，避免同一名称出现在多个位置。以下命令适用于 macOS、Linux 和 Git Bash。

```bash
git clone https://github.com/heliospanda-design/video-director.git "$HOME/.agents/skills/video-director"
```

只给一个项目使用时，把目标目录换成该项目下的 `.agents/skills/video-director`。也可以解压 ZIP 后手动放入，确保 `SKILL.md` 就在 `video-director` 目录内。在 Codex 里输入 `$video-director`，没有出现时重启 Codex。参见 [Codex 官方安装说明](https://developers.openai.com/codex/skills/)。

## 从一句话开始

**产品介绍**。可以直接把下面这段发给 Codex。

```text
用 $video-director 做一条 30 秒竖版短片，给第一次养绿植的人看。
主角是会显示土壤湿度的花盆。先让观众看见主人差点重复浇水，
再拍出花盆怎样提醒他。画幅 1080 × 1920，轻松一点。
先给我可批注的分章台词、分镜关键帧、角色图和三版中文旁白试听。
```

**改稿**。可以上传意见文件，也可以直接在对话里说。

```text
02.1 按我的批注改。旁白用 B，花盆造型不动。
先做 01.1 到 02.1 的转场样片，其他镜头先别渲染。
```

**做整片**。满意后明确告诉它用哪个版本。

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

**只确认选声、勾选审阅项或导出意见都不会启动整片制作。** 涉及绘图、语音合成、口型和渲染时，Codex 会使用当前环境中可用的工具。仓库自带审阅页生成器，不捆绑模型、音色库、密钥或视频渲染引擎。缺少素材时应标出待补项。

## 单独生成审阅页

需要 Python 3.9 或更高版本，只用标准库。在仓库根目录运行以下命令。

```bash
python3 scripts/review.py examples/planter/review.json -o review.html
```

收到导出的意见文件后，将其另存为 `feedback.json`，再核对所属版本。

```bash
python3 scripts/review.py examples/planter/review.json --feedback feedback.json
```

自制一集可复制 [示例目录](examples/planter/)，替换图片和清单。带声音的清单格式见 [素材与批注说明](references/review.md)。审阅页会嵌入媒体，发出去前请核对每张图、每段声音的分享权限。示例与工具测试可用 `python3 -m unittest discover -s tests` 运行。

## 许可

本仓库按 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE) 公开源码，标识为 `LicenseRef-MITNC-1.0`。这是允许广泛使用、包含特定排除条款的源码可用许可，不属于标准 MIT 或 [OSI 定义的开源许可](https://opensource.org/osd)。

第 2 条排除 Anthropic、相关方及为其利益运行的指定系统。第 2(c) 条保留独立用户为自身的非 Anthropic 目的选择工具的权利，同时不向 Anthropic 授予保留、训练或评估该作品的权利。再分发时请保留许可要求的声明与排除条款。具体范围以 [本仓库许可全文](LICENSE) 为准，原文见 [上游存档版本](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE)。
