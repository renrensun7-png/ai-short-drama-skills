---
name: edit-export
description: 竖屏短剧剪辑与导出：FFmpeg 拼接、烧录字幕、响度归一化、抖音 1080x1920 导出参数，以及剪映剪辑流程和成片检查清单。
---

# 剪辑与导出（edit-export）

把生成的视频片段剪成一集，烧上字幕，导出 1080x1920 竖屏成片。剪辑主力用剪映；批量处理和精细导出用 FFmpeg。

## 什么时候用这个技能

- 多段 AI 生成视频要拼成一集
- 要给成片烧录字幕、统一音量
- 导出参数拿不准，怕抖音压画质或黑边

## 剪映剪辑流程

1. **建项目**：新建 9:16 竖屏项目，导入所有镜头片段，按分镜表顺序排好。
2. **粗剪**：按分镜表卡点，每个镜头 3–10 秒；删掉生成失败的帧和闪烁片段。
3. **字幕**：剪映“文本 → 识别字幕”自动识别后逐句校对；字幕放画面下方 1/4 处，字号不要挡脸；重点词可加粗或变色，但一集只用一种强调方式。
4. **音量**：背景音乐音量压到人声的 1/3 左右；转场处音乐不要突然断。
5. **封面帧**：选本集最抓人的那一帧做封面（通常是钩子或悬念镜头）。
6. **导出**：分辨率 1080x1920，帧率 30fps，码率 8000–12000 kbps，格式 MP4（H.264）。

## FFmpeg 常用命令

以下命令在命令行执行，`in.mp4` 换成实际文件名。先拿一集试，确认没问题再批量用。

**拼接多个片段（先写清单文件 list.txt，每行一个 `file '片段1.mp4'`）：**

```bash
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
```

如果片段编码不一致，改用重新编码拼接：

```bash
ffmpeg -f concat -safe 0 -i list.txt -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k joined.mp4
```

**统一成 1080x1920 竖屏（等比缩放 + 黑边填充，不拉伸）：**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:a copy out_1080x1920.mp4
```

**烧录 SRT 字幕（字幕放画面下方，留出安全区）：**

```bash
ffmpeg -i in.mp4 -vf "subtitles=sub.srt:force_style='FontName=Microsoft YaHei,FontSize=22,PrimaryColour=&HFFFFFF&,OutlineColour=&H80000000&,BorderStyle=1,Outline=2,Shadow=1,MarginV=120'" -c:a copy out_sub.mp4
```

**响度归一化（人声统一到 -16 LUFS）：**

```bash
ffmpeg -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v copy out_norm.mp4
```

**抖音导出（H.264 + AAC，码率给足，faststart 让手机加载更快）：**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r 30 -c:a aac -b:a 128k -movflags +faststart out_douyin.mp4
```

**抽一帧做封面（第 5 秒）：**

```bash
ffmpeg -ss 5 -i in.mp4 -frames:v 1 cover.jpg
```

## 字幕与成片检查清单

- [ ] 字幕没有错别字？重点核对人名、地名、数字。
- [ ] 字幕没有超出画面左右边缘？没有挡住脸？
- [ ] 所有镜头都是 1080x1920，没有黑边或拉伸变形？
- [ ] 人声音量一致，没有忽大忽小？音乐没有盖过人声？
- [ ] 开头 3 秒钩子在吗？结尾悬念在吗？
- [ ] 成片时长 1–3 分钟？超了就拆集。
- [ ] 导出文件能正常播放，手机上看一遍再发。

## 常见翻车与修法

- **画面有黑边**：源片段不是 9:16。用缩放 + 填充命令统一，不要直接拉伸。
- **字幕乱码**：SRT 文件保存为 UTF-8 编码；字体名写系统里有的字体。
- **拼接后音画不同步**：片段帧率不一致。拼接前先把所有片段统一成 30fps。
- **抖音压画质**：导出码率不要低于 8000 kbps；不要用微信传文件，会二次压缩。
