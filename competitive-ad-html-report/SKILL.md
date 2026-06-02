---
name: competitive-ad-html-report
description: 生成竞品广告分析HTML报告，支持主题分组、hover视频播放、Mobbin风格视觉设计，内置媒体内联、响应式布局、视频懒加载功能
version: 1.1.0
author: 陈聪
tags: [广告分析, 竞品分析, HTML报告, 可视化]
---
# Competitive Ad HTML Report Skill

生成标准化的竞品广告分析HTML报告，符合Mobbin视觉风格：
- 主题分组展示模式，每个主题包含标题、导语和相关案例
- 案例卡片支持hover播放视频（含播放图标叠加层），静态图片自动标识
- 响应式布局，适配桌面/平板/移动设备
- 媒体资源自动base64内联，生成单文件HTML可直接分享
- 支持自定义筛选条件展示、footer来源链接配置

## 媒体清晰度要求（⭐ 关键约束）

调用方（如 `inspiration-smart-search`）在准备 media 资源时，必须遵循以下标准：

| 资源类型 | 处理方式 | 质量参数 |
|---------|---------|---------|
| **图片** | PIL resize ≤ 1080px 宽，保持纵横比 | JPEG quality=90, LANCZOS 重采样 |
| **视频** | ⛔ 禁止压缩，直接使用原始文件 | 保持源分辨率和码率 |
| **视频封面 (poster)** | PyAV 从 25% 位置提取关键帧 | ≤ 1080px 宽, JPEG quality=90 |

**禁止事项:**
- ⛔ 禁止将图片缩放到 480px 或更小（会导致模糊）
- ⛔ 禁止使用 ffmpeg/crf 压缩视频（会导致画质损失）
- ⛔ 禁止使用低于 quality=85 的 JPEG 压缩

**文件大小限制:**
- 单 HTML 文件 ≤ 50MB（含所有 base64 媒体）
- 超过 50MB 时，视频改用 URL 外链引用（不做 base64 内联）

## 输入参数
| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| themes | list[dict] | 是 | 主题列表，每个主题包含：n(序号如"01"), title(主题名), lead(导语), case_ids(关联案例ID列表) |
| cases | dict | 是 | 案例字典，key为案例ID，value包含：platform(平台), brand(品牌), title(案例手法标题), desc(匹配主题说明) |
| media | dict | 是 | 媒体资源字典，key为案例ID，value包含：poster(封面图本地路径), video(可选，视频本地路径) |
| filter_groups | list[tuple] | 是 | 筛选组列表，每个元组包含(label, qkey, values) |
| footer_source_link | str | 是 | footer数据来源跳转链接 |
| footer_source_text | str | 是 | footer数据来源显示文本 |
| report_title | str | 是 | 报告标题 |
| report_deck | str | 是 | 报告导语 |
| output_path | str | 是 | 生成HTML的输出路径 |

## 输出
返回生成的HTML文件路径和大小信息
