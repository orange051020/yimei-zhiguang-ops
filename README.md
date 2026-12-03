# 伊美之光运营 Skill · 仓库说明

本仓库是「伊美之光·华商店」（广州华商学院校内美容SPA）的新媒体内容运营 Skill 包，包含对话全流程记录、方法论、素材索引、可复用脚本与关键成果。

## 目录结构
- `SKILL.md` —— Skill 主入口（触发条件、铁律、任务流程）
- `references/methodology.md` —— 内容方法论：三平台语言、痛点母题、红线词、写作风格、规格
- `references/project-memory.md` —— 项目长期笔记
- `references/conversation-history.md` —— 对话全流程记录（16份工作日志全文，2026-10-28 ~ 11-27）
- `references/asset-index.md` —— 桌面运营文件夹 604 个素材的完整路径/大小索引
- `scripts/` —— 公众号长图生成脚本（A版备考 / 健身版）
- `assets/` —— 关键成果文件（图文成品、长图、docx、SRT、视频、封面图）

## 素材说明
桌面原始素材共 7.3GB（145 视频 / 432 图 / 4 zip），本仓库已上传 51 个文件（约 36MB）：
- 已上传：全部文字资产（方法论/对话记录/索引/脚本/SRT）、关键图文成果（成品图、公众号冷调图、长图各版本、docx）；
- 未上传：约 10 个超 GitHub 100MB 硬限制的文件（`伊美.zip` 964MB、`1103.zip` 375MB、部分 MOV/MP4），以及两个成片 MP4（14.7MB / 72.2MB，受当前网络大请求体限制传输失败）；
- 全部素材（含未上传部分）的完整索引见 `references/asset-index.md`，本地仍在 `C:\Users\12726\Desktop\新媒体运营`。

## 大文件分片上传（Release: media-assets）
超出 Git 单文件限制的素材已切分为 9MB 分片，上传在 GitHub Release `media-assets` 中（约 250 片，持续上传中）。

**还原方法：**
1. 打开 https://github.com/orange051020/yimei-zhiguang-ops/releases/tag/media-assets
2. 下载所有 `part-*.bin` 到一个文件夹
3. 运行 `python scripts/merge_release_parts.py <分片文件夹> <输出文件夹>`
4. 脚本会按 tag 合并并输出 md5，对照 `references/asset-index.md` 核对大小

分片 tag → 原文件对应见 `scripts/merge_release_parts.py` 的 MAP。已验证 72MB 视频的 9 个分片合并后与原文件 md5 完全一致。

## 安全提示
本仓库为公开仓库，请勿将 Token、密码等凭据提交进来。本地 Skill 路径：`~/.workbuddy/skills/yimei-zhiguang-ops/`。
