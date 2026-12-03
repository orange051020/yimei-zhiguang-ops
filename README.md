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

## 大文件下载（Release: media-assets）
超出 Git 单文件限制的 12 个大文件（共 2.39GB）**已全部完整上传**，无需合并分片，直接点文件名下载即可：

| 文件名 | 大小 | 原文件 |
|---|---|---|
| video-1127-final.mp4 | 72.2 MB | 11月27日.mp4 |
| video-ispa-30s.mp4 | 14.7 MB | i人SPA-治愈按摩-30s.mp4 |
| archive-yimei.zip | 963.9 MB | 伊美.zip |
| archive-1103.zip | 374.7 MB | 1103.zip |
| archive-2026-11-24.zip | 114.8 MB | 2026.11.24.zip |
| video-IMG-6490.MOV | 142.4 MB | IMG_6490.MOV |
| video-MVI-2647.MP4 | 116.8 MB | MVI_2647.MP4 |
| video-MVI-2647-partial.bin | 116.8 MB | MVI_2647.MP4.baiduyun.p.downloading |
| video-C0757-2.MP4 | 108.0 MB | C0757.MP4（素材目录） |
| video-MVI-2647-copy.MP4 | 116.8 MB | MVI_2647(1).MP4 |
| video-IMG-6480.MOV | 106.0 MB | IMG_6480.MOV |
| video-C0757.MP4 | 108.0 MB | C0757.MP4（视频目录） |

下载地址：https://github.com/orange051020/yimei-zhiguang-ops/releases/tag/media-assets

已逐一核对：GitHub 上每个文件的字节数与本地原文件完全一致。

遗留的 10 个 `part-*.bin` 是中途改用直传前的冗余分片（对应文件已有完整版），**不需要下载**。如误下载，可用 `scripts/merge_release_parts.py` 合并核对。

## 安全提示
本仓库为公开仓库，请勿将 Token、密码等凭据提交进来。本地 Skill 路径：`~/.workbuddy/skills/yimei-zhiguang-ops/`。
