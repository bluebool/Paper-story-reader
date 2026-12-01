# Paper Story Reader

**Paper Story Reader** 是一个开源 Agent Skill，用于帮助 AI 将论文理解为一条完整、可验证的研究论证，而不是生成笼统摘要或机械的逐节分点。

## 它解决什么问题

通用 AI 在讲解论文时经常走向两个极端：要么只给出宽泛概括，让科研人员仍然不清楚论文真正解决了什么；要么陷入逐句、逐节和大量分点，导致论文的核心主线消失。

本项目提供两种阅读模式：

- **略读：**快速建立论文的大局观、文献定位、核心图与关键证据链。
- **精读：**保留完整流程，适合审稿、复现和深入研究。

无论选择哪种模式，AI 都按照同一条论证主线开展分析：

```text
选择略读或精读模式
    ↓
阅读该模式所需的论文内容
    ↓
重建背景、动机与核心问题
    ↓
核实相关工作并判断论文的领域定位
    ↓
暂停，等待用户决定是否继续
    ↓
在彩色 HTML 中完整翻译并标注摘要和引言
    ↓
再次暂停，等待用户阅读
    ↓
讲解核心图表；精读模式逐一审查全部主要图表
    ↓
建立 Claim–Evidence 证据链
    ↓
判断论文是否真正解决了提出的问题
```

## 主要能力

- 在开始分析前询问用户选择略读或精读模式。
- 略读模式聚焦能够建立研究主线的章节、主图和关键证据。
- 精读模式先完整阅读论文正文，而不是只依赖摘要和结论。
- 明确区分研究背景、研究动机和具体问题。
- 阅读论文 Related Work，并通过原始文献独立核实论文定位。
- 将贡献定位为：尚未被系统解决的问题、已有问题的新解决方案，或成熟方向中的增量提升。
- 将摘要和引言完整翻译到独立的彩色 HTML 文件中，并标注背景、动机、问题、方法与 Claim；聊天中不重复粘贴全文。
- 结合正文逻辑讲解主图，而不是只描述图中的模块。
- 将每个核心 Claim 与具体实验、图表、消融或理论证据对应。
- 说明证据能够证明什么，以及不能证明什么。
- 用连贯的研究故事组织输出，避免碎片化信息堆砌。

## 安装

可安装的 Skill 位于 [`skills/paper-story-reader`](skills/paper-story-reader)。

在 Windows PowerShell 中安装到 Codex：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills" | Out-Null
Copy-Item -Recurse -Force ".\skills\paper-story-reader" "$env:USERPROFILE\.agents\skills\paper-story-reader"
```

在 macOS 或 Linux 中：

```bash
mkdir -p ~/.agents/skills
cp -R skills/paper-story-reader ~/.agents/skills/paper-story-reader
```

安装后请新建一个 Codex 任务，使 Codex 重新发现该 Skill。

## 使用

上传论文 PDF 或提供论文链接后调用：

```text
使用 $paper-story-reader 帮我完整理解这篇论文。
```

Skill 会先询问阅读模式，也可以在调用时直接指定：

```text
使用 $paper-story-reader 略读这篇论文。
使用 $paper-story-reader 精读这篇论文，用于审稿和复现。
```

第一阶段完成大局分析与文献定位。第二阶段将摘要和引言的完整着色翻译写入 HTML，聊天中只提供文件链接和简短阅读提示。Skill 会在进入翻译和图表证据分析前主动暂停，确保用户先建立整体理解。

更多示例见 [`examples/prompts.md`](examples/prompts.md)。

## 核心原则

- **Macro-first：**先建立大局观，再进入细节。
- **Argument-centered：**围绕论证主线，而非论文目录组织内容。
- **Evidence-linked：**每项主要结论都必须对应证据。
- **Adaptive-depth：**根据论文难度与用户背景调整深度。
- **Critical but fair：**识别真实问题，但不为批判而批判。
- **No fragmented dumping：**不把大量分点当作深入理解。
- **No generic praise：**不使用缺乏依据的泛化评价。

## 验证

使用 Python 3 运行：

```bash
python tests/check_repository.py
```

项目采用 [MIT License](LICENSE) 开源。
