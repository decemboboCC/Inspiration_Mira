---
name: inspiration-smart-search
description: >-
  Inspiration Smart Search v2.0 — Search and analyze competitive ad cases for XFN teams. Data source locked to two canonical references: the [Ads Journey] Case Collection Lark Base, and the Ad Framework Playbook docx. Uses U/A/P/C (User/Advertiser/Product/Creative) framework plus Q1-Q5 multi-select pre-analysis dialog (Stage/User/Advertiser/Format/Time, with conflict detection and bilingual support) to clarify topic before searching. Final output is an HTML report. Trigger when user wants to find competitive ad cases, analyze ad format trends, search competitive intelligence, explore how competitors solve a problem (e.g. shorten conversion path, raise info density), or asks 竞品怎么做X / X方向的竞品案例 / competitive analysis / ad format trends / 广告样式趋势 / 竞品分析 / 竞品 case / 广告灵感. Also trigger on: 竞品, competitive case, ad format, 广告样式, 广告迭代, ads inspiration.
---

# Inspiration Smart Search (v2.0)

> **目标**：让 XFN 团队快速、精准地从**两个固定数据源**中检索竞品广告 case,按 U/A/P/C 四维度结构化呈现,最终输出 **HTML 报告**。
> **v2.0 变更要点**(相对 v1.0):
> 1. **数据源锁定**为 [Ads Journey] Case Collection Lark Base + Ad Framework Playbook 两个链接(替代原"竞品 Case 群"IM 数据源)
> 2. **追问法升级**为 Q1-Q5 多选+冲突检测+时间窗+双语 的预分析问答
> 3. **输出格式**改为 HTML(不再是 Feishu 文档)
> 4. HTML 前端样式细节 **TBD**(待与用户进一步对齐)

---

## 1. INTENT MATCHING

当用户表达以下意图时触发本 skill:

| 用户表达 | 示例 |
|---------|------|
| **Problem-oriented**(找解决方案) | "竞品怎么缩短转化链路"、"how do competitors shorten conversion path"、"图片广告如何展示更多信息" |
| **Direction-oriented**(找方向案例) | "in-app checkout 方向的竞品案例"、"AI 购物方向的竞品" |
| **泛竞品调研** | "ins 最近的迭代思路"、"看看 Snapchat 最近在做什么" |
| **特定主题** | "广告样式新趋势"、"找一些 IAB 优化的 case" |

⛔ **不触发**:纯自家产品分析、纯外部资讯检索、与广告无关的竞品研究。

---

## 2. DATA SOURCE — 锁定两个链接(MANDATORY ⭐ v2.0 核心规则 #1)

⛔ **本 skill 的所有 case 与框架解释必须且只能来自下面这两个链接,严禁使用其他来源(包括但不限于:IM 群消息、Web Search、训练知识、模型记忆中的旧案例)。**

### 2.1 数据源 A — Case Collection(case 来源)

| 字段 | 值 |
|------|-----|
| **名称** | [Ads Journey] Case Collection 2026 |
| **形态** | Lark Base(多维表格) |
| **app_token** | `IgwAb4XLCaSbeAs90K6lvy3tgtd` |
| **table_id** | `tbllozNisuYbncjA` |
| **URL** | `https://bytedance.sg.larkoffice.com/base/IgwAb4XLCaSbeAs90K6lvy3tgtd?table=tbllozNisuYbncjA` |
| **用途** | 提供具体 case(广告截图/录屏/文案/链接);每条记录 = 1 个 case |

#### 2.1.1 拉取规则(强制)

- ⛔ **禁止复用本地 manifest / 缓存 / json 文件**。每次任务开始必须**重新拉取 Lark Base 全量记录**,即使同一 session 内已拉过也要重拉。理由:Case Collection 会持续被人工新增记录,缓存会让分析样本永远停留在旧时间窗。
- ✅ 拉取工具:`lark-base-skill` 的 `list-records` API(分页拉完所有记录)。
- ✅ 拉取后按用户指定的 `time_range`(默认近 90 天)做时间过滤。
- ✅ 附件下载链路:`list-records` 返回的 `file_token` 是**伪 token**,必须先用 `get-record` 拿到真实 `file_token`,再调 `lark-drive-wiki-skill download-media <real_file_token>` 下载。

### 2.2 数据源 B — Framework Playbook(框架/解读来源)

| 字段 | 值 |
|------|-----|
| **名称** | Ad Framework Playbook |
| **形态** | Feishu Docx |
| **URL** | `https://bytedance.sg.larkoffice.com/docx/Y5Zxd1sfVo8cevxs84klt65Dgvb` |
| **用途** | 提供 U/A/P/C 四维度的标准词表、广告样式/阶段的术语定义、解读 case 时的"语言系统";**作为参考而非硬性规则**——case 解读优先于框架措辞 |

#### 2.2.1 使用规则

- ✅ 首次进入主题或用户对术语有疑问时,可调 `lark-doc +fetch` 读取 Playbook 提取 U/A/P/C 词表。
- ✅ 解读 case 时套用 Playbook 的术语(如 Stage、Creative.format 的标准命名)。
- ⛔ 不要把 Playbook 当作 case 数据源(它不包含 case,只含框架定义)。
- ⛔ 不要把 Playbook 的词表当作"必须严格匹配"的硬过滤——它是用来对齐措辞的参考。

---

## 3. U/A/P/C FRAMEWORK(双重用途)

U/A/P/C 既用于**澄清用户主题**(Q1-Q5 追问),也用于**逐 case 拆解呈现**(HTML 输出)。

| 维度 | 含义 | 典型取值 |
|------|------|----------|
| **U** User | 广告触达的用户所处阶段 | Awareness(浏览) / Consideration(比较挑选) / Conversion(高意图) |
| **A** Advertiser | 广告主类型 | 电商单品牌 / 多商家聚合平台 / App install / 本地商家/服务 |
| **P** Product | 广告投放的产品类型 | 普通商品 / 高价商品 / App / Travel / 到店服务类 |
| **C** Creative | 广告素材形态 | Video / Image / Carousel(可按行业细分,如电影预告片、人物采访等) |

---

## 4. PRE-ANALYSIS DIALOG — Q1-Q5 多选追问法(MANDATORY ⭐ v2.0 核心规则 #2)

⛔ **在执行任何检索之前,必须先完成 Q1-Q5 主题澄清对话**,除非用户在初始消息中已显式提供全部 5 维信息或主动说"直接开始"。

### ⭐ 格式硬约束(MANDATORY — 违反即为 BUG)

1. **选项编号必须使用大写英文字母** A / B / C / D / E / F / G。⛔ 严禁使用 ①②③④⑤⑥⑦、1/2/3/4/5、(1)(2)(3) 或任何数字编号。
2. **选项必须竖排,一行一个**。⛔ 严禁将多个选项写在同一行。
3. 每个选项格式为:`  X. 选项文本`(两空格缩进 + 字母 + 英文句点 + 空格 + 文本）

### 4.1 五题清单(一次性发出,用户可单选/多选/跳过)

```
为了精准命中你想看的 case,请帮我快速确认 5 件事(可单选/多选/跳过,跳过则用默认):

🎯 主题(必填) → 你想看广告样式在解决什么问题,或往哪个方向迭代?
   例:"图片广告如何展示更多信息" / "缩短转化链路" / "in-app checkout"

────────────────────────────

Q1. 用户阶段(User) — 广告触达的用户处于什么阶段?
  A. Awareness / 浏览(随便逛,无明确意图)
  B. Consideration / 比较挑选(有意图,在比价/挑款)
  C. Conversion / 高意图(准备下单/转化)
  D. 不限

Q2. 广告主(Advertiser) — 主要看哪类广告主的做法?
  A. 电商单品牌
  B. 多商家聚合平台
  C. App install
  D. 本地商家/服务
  E. 不限

Q3. 广告素材(Creative) — 关注哪种素材形态?
  A. Video
  B. Image
  C. Carousel
  D. 不限

Q4. 广告投放的产品(Product) — 广告推的是什么类型的产品?
  A. 普通商品
  B. 高价商品/奢侈品
  C. App
  D. Travel(酒店/机票)
  E. 到店服务类
  F. 不限

Q5. 时间窗(Time) — 看多久内的 case?
  A. 近 30 天
  B. 近 3 月(默认)
  C. 近 6 月
  D. 不限时间

回复格式:可以直接说"Q1:AB Q2:E Q3:A Q4:F Q5:B"
也可以说"主题=XXX,其他都不限"
```

### 4.2 多选与冲突检测

- ✅ 每题可多选(如 Q3:AB)。
- ✅ **Q3 动态扩展**:如果用户的主题涉及特定行业(如电影、游戏等),可在 Q3 的选项中追加行业细分子选项(如电影预告片、人物采访等)。此规则为内部逻辑,追加的选项直接列出即可,不要向用户解释"为什么多了选项"。
- ✅ **冲突检测**:若用户选择互斥组合,需明确指出并请用户裁决。常见冲突:
  - Q1 同时选 A(Awareness) + C(Conversion) → 跨度过大,提示用户聚焦
  - Q3 选 A(Video) + 用户主题强调"图片广告" → 提示矛盾,请用户裁决
  - Q4 选 D(Travel) + Q2 选 D(本地商家/服务) → 可能交叉但供给稀少,提示确认
- ⛔ 不要静默忽略冲突。

### 4.3 输出纪律(MANDATORY)

⛔ **Q1-Q5 模板中的内容=给用户看的内容。** 任何"注释/备注/内部说明"类信息严禁出现在用户可见的追问输出中。只输出问题题干 + 选项列表,不附加任何解释性括注。

### 4.4 双语支持

- ✅ 用户用中文提问 → 用中文出 Q1-Q5;用英文 → 用英文出。
- ✅ 用户混用 → 用中文(覆盖主语种)。

### 4.5 跳过追问的条件

仅当以下任一成立时,可跳过 Q1-Q5:
- 用户初始消息已显式给出全部 5 维(罕见)
- 用户主动说"直接开始/skip/不用问"——此时各维度按默认值(全不限 + 时间 = 近 3 月)
- 续作请求(用户基于上一轮 Q1-Q5 结果做微调,如"再看一下 Q4 改成 E")

### 4.6 已收集字段确认

用户回答后,必须先输出确认块,再开始检索:

```
✅ 已收集:
- 主题:如何引导低意图用户了解新产品
- Q1 User:Awareness(浏览)
- Q2 Advertiser:不限
- Q3 Creative:不限
- Q4 Product:普通商品
- Q5 Time:近 3 月(2026-03-01 ~ 2026-05-31)

开始从 [Ads Journey] Case Collection 拉取 + 筛选...
```

---

## 5. CASE GATE — 数量与质量门槛

| matched case 数 | 处理 |
|----------------|------|
| **≥ 5** | 直接做深度分析(主题 + U/A/P/C 拆解 + 跨 case patterns) |
| **3-4** | 做分析但在 HTML 头部 callout 说明"样本偏少,结论仅供参考",并主动建议放宽 Q1/Q4/Q5 |
| **1-2** | 不直接出 HTML,反问用户:"当前筛选只命中 N 个 case,要不要放宽 [具体维度]?" |
| **0** | 失败,告知用户"在两个数据源内未命中任何 case",列出已尝试的过滤组合,建议调整 |

⛔ 不允许凭空补 case 凑数,也不允许用模型记忆里的旧 case 替代。

---

## 6. OUTPUT FORMAT — HTML 报告(MANDATORY ⭐ v2.0 核心规则 #3)

⛔ **本 skill 的最终交付物必须是单文件 HTML 报告**,不再生成 Feishu 文档/Sheet/Bitable。

### 6.1 生成方式 — 调用内置 `generate_report.py` 模块

HTML 报告的视觉模板和渲染逻辑由本 skill 包内的 **`generate_report.py`** 独立维护。主 SKILL.md 负责数据采集和分析逻辑,`generate_report.py` 负责 HTML 渲染。二者解耦:
- **改数据/分析逻辑** → 改 SKILL.md
- **改 HTML 样式/模板/交互** → 只改 `generate_report.py`

本 skill 的执行流程：
1. 准备数据（themes / cases / media / filter_groups 等）
2. 将数据写入 JSON 文件
3. 调用 `generate_report.py` 生成 HTML

#### 调用方式

```bash
# SKILL_DIR = 本 skill 所在目录(即 SKILL.md 同级)
python3 "$SKILL_DIR/generate_report.py" input.json
```

> ⚠️ `$SKILL_DIR` 在运行时解析为本 skill 的安装路径。不要硬编码绝对路径。

#### 输入 JSON Schema

```json
{
  "themes": [
    {"n": "01", "title": "主题名", "lead": "导语", "case_ids": ["c1", "c2"]}
  ],
  "cases": {
    "c1": {"platform": "INSTAGRAM", "brand": "BrandX", "title": "手法标题", "desc": "匹配主题说明"}
  },
  "media": {
    "c1": {"poster": "/abs/path/cover.jpg", "video": "/abs/path/video.mp4"}
  },
  "filter_groups": [["USER", "Q1", ["不限"]], ["ADVERTISER", "Q2", ["电商单品牌"]]],
  "footer_source_link": "https://...",
  "footer_source_text": "数据源名称",
  "report_title": "报告标题",
  "report_deck": "报告导语 HTML(支持 <b> 标签)",
  "output_path": "/abs/path/output.html"
}
```

#### 输出

- 单文件 HTML,所有 CSS 内联,媒体 base64 内联
- 响应式布局(桌面优先),Mobbin 视觉风格
- 支持 hover 播放视频、badge 标识 VIDEO/IMAGE
- 生成后上传并返回 URL 给用户

### 6.2 媒体资源处理(本 skill 负责准备)

#### ⭐ 清晰度优先原则

媒体质量直接影响报告体验,必须遵循以下规则:

**图片处理:**
- 下载原始图后,**最大宽度限制为 1080px**(非 480px),保持纵横比缩放
- 输出格式 JPEG,quality=90(高质量)
- 使用 `PIL.Image` + `Image.LANCZOS` 高质量重采样
- 若原图宽度 ≤ 1080px,则不做任何缩放,直接转 JPEG quality=90

**视频处理:**
- ⛔ **禁止压缩视频**。直接使用原始下载文件,保持源分辨率和码率
- 视频封面(poster):从视频 25% 位置提取关键帧,最大宽度 1080px,quality=90
- 使用 PyAV 库(`import av`)进行帧提取,不依赖 ffmpeg CLI

**文件大小控制:**
- 若单个 HTML 文件(含 base64 内联媒体)超过 50MB,则对视频改用外链方案:上传到 TOS/飞书 → 用 URL src 引用(不做 base64 内联)
- 图片始终 base64 内联(单张经处理后通常 50-400KB)

**技术栈:**
- 图片处理:`from PIL import Image` (Pillow)
- 视频帧提取:`import av` (PyAV)
- ⛔ 不要依赖 ffmpeg / ImageMagick CLI(沙箱环境可能未安装)

- media dict 中的路径必须是**绝对路径**

### 6.3 扩展说明

`generate_report.py` 与 SKILL.md 打包在同一个 skill zip 中,但逻辑独立。未来如需调整 HTML 视觉(配色/字体/卡片/交互),只需更新 `generate_report.py` 并重新打包部署,无需改动 SKILL.md 中的数据采集和分析逻辑。

---

## 7. EXECUTION WORKFLOW

```
1. Parse user input → 识别主题(theme)与已显式给出的 Q1-Q5 维度
2. 执行 Q1-Q5 多选追问(§4),除非满足跳过条件
3. 输出"已收集字段确认"块
4. 调 lark-base-skill 全量拉取 Case Collection(§2.1.1,禁止用缓存)
5. 按 Q5 时间窗过滤
6. 按 Q1-Q4 维度做语义筛选 → 评估命中数,按 §5 Case Gate 决策
7. (可选)调 lark-doc +fetch 读 Framework Playbook 校准 U/A/P/C 词表
8. 对命中 case 逐条做 U/A/P/C 拆解(⭐ 多信号联合解读):
   - 下载附件(走 get-record 取真 file_token → download-media)
   - 图片处理:PIL resize ≤ 1080px + quality=90
   - 视频:直接使用原始文件(不压缩);用 PyAV 提取 poster 关键帧
   - ⭐ **联合解读**:必须同时读取该 case 记录中的**文字描述/评论信息** + **图片&视频内容**,二者结合才能完整理解 case 的手法、上下文和意图。禁止只看附件不看文字,也禁止只看文字不看附件。
9. 跨 case 归纳 3-5 条共性 patterns(case ≥ 5 时)→ 组装 themes
10. 准备 input.json(themes/cases/media/filter_groups/report_title/report_deck/output_path)
11. 调用内置 generate_report.py 生成 HTML:
    python3 "$SKILL_DIR/generate_report.py" input.json
12. 上传生成的 HTML → 返回 URL 给用户
```

---

## 8. ERROR HANDLING

| 场景 | 处理 |
|------|------|
| 用户既无主题也无 Q1-Q5 | 触发 Q1-Q5 追问(§4) |
| time_range 缺失 | 默认近 3 月 + 明确告知"已使用默认时间窗:近 3 月" |
| Lark Base 拉取失败 | 提示用户检查权限 / 数据源临时不可用,列出 app_token 让用户验证 |
| 命中 case = 0 | 走 §5 Case Gate(失败路径) |
| 命中 case = 1-2 | 走 §5 Case Gate(反问路径) |
| 附件 file_token 404 | 先用 get-record 取真 file_token 重试;仍失败则在 HTML 中用占位符并 callout 说明 |
| HTML 超过 50MB | 改外链方案(上传 TOS / 飞书 → URL 引用) |
| 用户提到 Q1-Q5 之外的维度(如"只看 IG") | 视为 Q3 的补充条件,加入筛选并在确认块中显式回显 |

---

## 9. GLOBAL RULES

1. **数据源锁定**:case 必须来自 §2.1 的 Lark Base;框架解读必须参考 §2.2 的 Playbook;禁止其他来源。
2. **每次重拉**:Lark Base 必须每次重新拉取,禁止复用任何本地 manifest / 缓存。
3. **必须追问**:除非满足 §4.4 的跳过条件,否则必须出 Q1-Q5。
4. **冲突要指出**:Q1-Q5 选项冲突必须显式提示用户裁决,不可静默归并。
5. **HTML 唯一交付物**:最终输出必须是 HTML 文件 + 可访问 URL;不要附带生成 Feishu 文档。
6. **U/A/P/C 必含**:每个 case 卡片必须给出 U/A/P/C 四行(任一缺失要在该行写"未明确")。
7. **样本透明**:HTML 头部必须回显"X cases / Y candidates / 数据源版本",让用户能反推筛选漏斗。
8. **默认值透明**:任何默认值(时间窗、不限维度等)必须在确认块和 HTML 头部明示。
9. **不凑数**:不允许用模型记忆/外部资讯/已下线 case 补足数量。
10. **HTML 渲染解耦**:HTML 视觉模板由同包内的 `generate_report.py` 独立维护;SKILL.md 只负责数据准备和 JSON 组装。改 HTML 样式 → 只改 `generate_report.py`;改数据/分析逻辑 → 只改 SKILL.md。
11. **多信号联合解读**:解读每个 case 时,必须同时结合记录中的文字描述/评论 + 附件图片&视频内容进行联合分析。禁止只看其中一种信号就下结论。文字提供上下文和意图说明,图片/视频提供具体手法细节,二者缺一不可。

---

## 10. VERSION HISTORY

| 版本 | 变更 |
|------|------|
| v1.0 | 初版,数据源 = 竞品 Case 群 IM 消息;输出 = Feishu 文档;追问 = 单模板字段补全 |
| **v2.0** | **数据源切换**为 [Ads Journey] Case Collection Lark Base + Ad Framework Playbook;**追问升级**为 Q1-Q5 多选+冲突检测+双语;**输出改为 HTML**;HTML 前端样式 TBD |
