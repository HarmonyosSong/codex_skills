# codex_skills

Codex Skills 中文使用文档（HarmonyOS 方向）

## 1. 仓库说明

本仓库用于集中维护一套可复用的 Codex Skills，重点覆盖 HarmonyOS ArkTS 开发、代码评审、构建诊断、崩溃分析、iOS OC 迁移等场景。

特点：
- 统一按 ADK 5 种 Skill 设计模式组织（Tool Wrapper、Generator、Reviewer、Inversion、Pipeline）。
- Skill 结构统一（`SKILL.md` + `references/` + `scripts/` + `assets/`）。
- 支持本地自动校验和模式一致性检查。

## 2. 目录结构

核心目录：
- `.system/`: 系统级 skill（官方文档、skill 创建、skill 安装）。
- `harmonyos-*`: HarmonyOS 专项 skill。
- `arkts-code-review-orchestrator/`: ArkTS 多角色评审编排。
- `ios-oc-to-arkts/`: Objective-C 到 ArkTS 迁移。
- `python-langchain-study-coach/`: Python/LangChain 学习教练。
- `adk-skill-pattern-builder/`: 新建/改造 skill 的元 skill。
- `harmonyos-ui-automation-id-sync/`: UI 自动化 ID 对齐与审计。

## 3. 快速使用

### 3.1 克隆仓库

```bash
git clone git@github.com:HarmonyosSong/codex_skills.git
cd codex_skills
```

### 3.2 放到 Codex 可发现路径（推荐）

```bash
mkdir -p ~/.codex/skills
rsync -a --exclude '.git' ./ ~/.codex/skills/
```

说明：放入 `~/.codex/skills` 后，重启 Codex 会话即可触发这些 skill。

### 3.3 在会话中触发 skill

用法示例（直接在对话中说）：
- `Use $harmonyos-arkts-coding 修复这个 ArkTS 页面空指针问题`
- `Use $harmonyos-hvigor-build-triage 帮我跑构建并定位报错`
- `Use $harmonyos-crash-log-analysis 分析这段 AppFault 日志`
- `Use $adk-skill-pattern-builder 帮我新建一个 skill`

## 4. 主要 Skill 清单

| Skill 名称 | 作用 |
|---|---|
| `harmonyos-arkts-version-gate` | 检测 Stage/FA 与 target API，做开发前门控 |
| `harmonyos-arkts-doc-rules` | 读取官方规则并输出可执行约束 |
| `harmonyos-arkts-coding` | ArkTS/ArkUI 实现与修复 |
| `harmonyos-arkts-quality-gate` | 质量门禁（扫描、回归、CI） |
| `harmonyos-hvigor-build-triage` | hvigor 构建与日志诊断 |
| `harmonyos-crash-log-analysis` | 崩溃/卡死日志分析 |
| `arkts-code-review-orchestrator` | 多角色并行代码评审 |
| `ios-oc-to-arkts` | OC 迁移到 ArkTS |
| `harmonyos-ui-automation-id-sync` | UI 自动化 ID 对齐与审计 |
| `adk-skill-pattern-builder` | 按 5 模式创建或重构 skill |

## 5. 新建 Skill（推荐流程）

推荐固定用元 skill：
- `Use $adk-skill-pattern-builder ...`

流程建议：
1. 先选模式（主模式 1 个，辅模式 0~2 个）。
2. 按模板生成 `SKILL.md` 与资源目录。
3. 补齐 `Pattern/Input Contract/Output Contract/Gates`。
4. 跑校验后再提交。

## 6. 校验命令

### 6.1 基础校验（frontmatter/命名）

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py <skill-dir>
```

### 6.2 5 模式一致性校验

```bash
python3 ~/.codex/skills/adk-skill-pattern-builder/scripts/check_pattern_conformance.py --skill-path <skill-dir>
```

### 6.3 全量批量校验示例

```bash
for f in $(find ~/.codex/skills -maxdepth 3 -type f -name SKILL.md); do
  d=$(dirname "$f")
  python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py "$d" || exit 1
  python3 ~/.codex/skills/adk-skill-pattern-builder/scripts/check_pattern_conformance.py --skill-path "$d" || exit 1
done
```

## 7. 更新与提交建议

建议提交前执行：
1. 仅修改目标 skill 相关文件，避免无关改动。
2. 跑完基础校验与模式校验。
3. 提交信息按功能描述，例如：
   - `feat: add harmonyos xxx skill`
   - `refactor: align skill with ADK 5 patterns`
   - `docs: update chinese usage guide`

## 8. 常见问题

Q: skill 改了但没生效？  
A: 通常是会话未重启或 skill 路径不在 `~/.codex/skills`，重启并确认路径后再试。

Q: 中文会不会影响触发？  
A: `description` 已采用“中文优先 + 英文关键词”策略，中文提问可正常触发。

Q: 校验报错 `Description cannot contain angle brackets`？  
A: frontmatter 的 `description` 里不要使用 `<` 或 `>` 字符。
