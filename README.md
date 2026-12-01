# AI 短剧技能包 · AI Short Drama Skills

![License](https://img.shields.io/badge/license-MIT-green)
![Skills](https://img.shields.io/badge/skills-6-blue)
![Tools](https://img.shields.io/badge/tools-Doubao%20%7C%20Jimeng%20%7C%20Kling-blue)

一套给 AI 短剧做的 Agent Skills（智能体技能包），覆盖从剧本到发布的一整条流水线：写剧本、画分镜、定角色、写视频提示词、剪辑导出、发布复盘。

A bundle of Agent Skills for AI-assisted vertical short-drama production: script, storyboard, character art, video prompts, editing/export, and publishing/review.

## 这是什么 / What it is

短剧是竖屏、1–3 分钟一集、抖音连载的格式。用 AI 做短剧，难的不是单张图、单个镜头，而是**整集、整部剧保持一致**：人物不能换脸、剧情不能散、节奏不能垮。

这个技能包把一套可复用的工作流写成 6 个技能，交给 Claude Code、Cursor 或任何支持 Agent Skills 的工具使用。每个技能解决流水线上的一个具体环节，带模板、检查清单和能直接用的示例。

## 包含的技能 / Skills

| 技能 | 说明 | 用来干什么 |
| --- | --- | --- |
| `short-drama-script` 短剧剧本 | 单集结构、前 3 秒钩子、结尾悬念、beat-sheet 模板 | 写一集剧本 |
| `storyboard` 分镜设计 | 镜头表、竖屏景别与运镜、连续性规则 | 把剧本拆成镜头，生成分镜表 |
| `character-art` 角色与美术设定 | 人物小传、长相与服装锁定、场景锁定文本块 | 保证多集人物不换脸、风格不漂移 |
| `video-prompts` 视频生成提示词 | 豆包 Seedance / 即梦 / 可灵提示词公式、负向提示词 | 把分镜翻译成视频生成提示词 |
| `edit-export` 剪辑与导出 | 剪映流程、FFmpeg 拼接 / 字幕 / 响度 / 抖音导出 | 剪成片、烧字幕、导出 1080x1920 |
| `publish-review` 发布与复盘 | 抖音发布清单、数据指标、复盘模板 | 发片、看数据、改下一集 |

## 完整工作流 / End-to-end workflow

```
点子 → short-drama-script（写一集剧本）
     → storyboard（拆分镜，生成分镜表）
     → character-art（定角色与美术锁定）
     → video-prompts（逐镜头写视频提示词，豆包/即梦/可灵生成）
     → edit-export（剪映剪辑，FFmpeg 导出 1080x1920）
     → publish-review（发抖音，看数据，复盘改下一集）
```

## 安装 / Install

把整个仓库（或单个技能文件夹）复制到你的 Agent Skills 目录：

```bash
# Claude Code
cp -r ai-short-drama-skills/* ~/.claude/skills/

# Cursor（项目级）
cp -r ai-short-drama-skills/* .cursor/skills/

# 只装一个技能也可以，例如只要剧本
cp -r ai-short-drama-skills/short-drama-script ~/.claude/skills/
```

装好后，在对话里直接说你要做什么，例如“用 short-drama-script 写第 3 集剧本”“按 storyboard 拆分镜”，Agent 会自动调用对应的技能。

每个技能都是一个文件夹，里面有一个 `SKILL.md`（技能说明 + 模板 + 示例），`storyboard` 还带一个 `scripts/shot-list.py` 小脚本，可以把 JSON 场景清单转成 Markdown 分镜表：

```bash
python storyboard/scripts/shot-list.py scenes.json -o shots.md
```

## 适用工具 / Tools covered

- 剧本与分镜：本技能包自带模板，不依赖特定工具
- 视频生成：豆包（Seedance）、即梦、可灵（图生视频）
- 剪辑：剪映；批量处理与导出：FFmpeg
- 发布：抖音（竖屏 9:16，1080x1920）

本技能包不涉及、不推荐、不声称支持其它剪辑或视频工具，请按你实际在用的工具选择。

## 说明 / Note

本技能包面向 **AI 辅助短剧制作**：AI 负责生成画面与初稿，人负责剧本、审美和最终成片。所有示例均为原创编写的示例，请勿直接照搬示例剧情发布；发布前请确认内容不侵犯他人版权。

This bundle is for **AI-assisted short-drama production**: AI generates visuals and drafts; humans own the script, taste, and final cut. All examples are original and written for illustration only — do not publish them as-is; make sure your published work does not infringe on anyone's copyright.

## License

MIT — 详见 [LICENSE](LICENSE)。
