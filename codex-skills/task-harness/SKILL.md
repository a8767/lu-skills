---
name: task-harness
description: "为跨会话、长时运行的 Agent 项目建立持久任务清单与进度文件。用于明确要求持续任务追踪；一次性待办、小改代码和普通需求拆解不触发。"

argument-hint: "[项目名称] [需求描述]"
disable-model-invocation: false
user-invocable: true
---

# Task Harness — 结构化任务管理系统

将任意需求拆解为结构化任务清单，为长时运行的 Agent 建立可靠的任务追踪系统。

基于 [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) 方法论。

## 何时使用

- 大型需求需要拆解为多个子任务
- 项目需要跨多个 Agent 会话持续开发
- 需要跟踪功能完成进度（已完成 / 未完成）
- 用户明确要求为长期 Agent 工作创建持久任务与进度文件；单纯要求列待办或拆解需求不触发本流程

不用于创建代理角色、Slash 命令或 hooks。

## 核心流程

### Step 1: 分析代码库

探索项目结构，理解：
- 技术栈（语言、框架、构建工具）
- 目录结构和架构模式
- 现有配置（package.json、go.mod 等）
- 关键入口文件
- 现有 `AGENTS.md` 和 Harness 文件；保留项目已有规则与进度，不要用模板覆盖它们。

如果确实需要替换已有文件，先展示准确目标与差异并取得确认；默认合并不冲突的章节，不整份覆盖。

### Step 2: 设计任务列表

根据用户需求，将工作拆解为具体的功能点（features）。每个功能点需要：
- 唯一的 `id`（如 `feat-01`、`v2-05`）
- `category` 分类（foundation、layout、components 等）
- `priority` 优先级（数字越小越优先）
- `description` 一句话描述
- `file` 主要涉及的文件路径（可为 null）
- `steps` 具体操作步骤数组（每步一个字符串）
- `passes` 布尔值（初始为 false）
- `verification` 验证条件

### Step 3: 🔴 CHECKPOINT — 确认写入范围

先展示拟创建或修改的文件清单，并确认目标项目目录。未得到确认时，只交付任务清单草案，不写入文件。

### Step 4: 复用已有文件，按需补充 Harness 文件

以下是可选文件示例；已有任务与进度文件满足需求时直接复用，不重复建立第二套状态源：

#### `feature_list.json` — 任务清单（唯一真相来源）

```json
{
  "project": "项目名称",
  "description": "项目描述",
  "features": [
    {
      "id": "feat-01",
      "category": "foundation",
      "priority": 1,
      "description": "一句话描述要做什么",
      "file": "path/to/main/file.js",
      "steps": [
        "具体步骤 1",
        "具体步骤 2"
      ],
      "passes": false,
      "verification": "如何验证这个功能已完成"
    }
  ]
}
```

完整模板见 [references/templates/feature_list.json](references/templates/feature_list.json)

**为什么用 JSON 而不是 Markdown？** 模型倾向于自由改写 Markdown 文件（改写措辞、重组结构、删除内容）。JSON 文件被模型更谨慎对待——更可能只修改特定字段。这对维护任务完整性至关重要。

#### `progress.txt` — 叙事性进度日志

记录每个会话的详细工作内容，供后续会话理解上下文。

完整模板见 [references/templates/progress.txt](references/templates/progress.txt)

#### `init.sh` — 环境初始化脚本

仅在项目确有初始化需求、脚本内容及副作用已核实且获准执行时使用；纯文本审查或仅恢复上下文时直接读取进度文件，不运行脚本，不承诺固定恢复时长。

完整模板见 [references/templates/init.sh](references/templates/init.sh)

#### `task.json` — 项目总览

记录里程碑、规则、文件清单等项目级信息。

完整模板见 [references/templates/task.json](references/templates/task.json)

### Step 5: 配置 AGENTS.md 规则

在项目的 `AGENTS.md` 文件中添加 Task Management System 章节，确保所有 Agent 会话遵循工作流。参考当前项目的 `AGENTS.md` 中的对应章节。

### Step 6: 首次验证

仅当本次创建或修改了已获准执行的初始化脚本时，在适配当前系统的 shell 中验证；只读审查不运行。确认：
- 脚本可正常执行
- feature_list.json 解析正确
- 进度统计准确显示

### Step 7: 输出下一步指引

告诉用户：
- 已创建的文件列表
- 如何开始第一个任务
- 如何在新会话中恢复工作

## Agent 工作流（每个会话）

```
1. Read existing task/progress files ← 按需恢复上下文，不自动运行初始化
2. Read progress.txt               ← 理解之前做了什么、为什么
3. Read feature_list.json          ← 找到优先级最高的未完成功能
4. Pick next ready feature         ← 选择当前请求范围内、已授权且依赖就绪的一项
5. Execute the feature's steps     ← 严格按步骤执行
6. Verify                          ← 必须实际验证，不要假设
7. Update feature_list.json        ← 只改 passes: false → true
8. git commit                      ← 若项目为 Git 仓库，且用户允许提交
9. git push                        ← 仅在已有远程且用户要求同步时
10. Append progress.txt            ← 记录该项结果；继续下一项已授权且依赖就绪的工作，直到当前请求完成或无可继续事项
```

## 严格规则

- **只修改 `passes` 字段**：在 feature_list.json 中，只将 `passes` 从 `false` 改为 `true`。永远不要删除功能、编辑描述、修改优先级或重组 JSON。
- **一次验证一个功能**：一次实现并验证一个功能，记录结果后继续当前请求范围内的下一个已授权功能。不得把批次大小当作会话结束条件，也不得擅自执行任务清单中本次请求未授权的其他功能。
- **Git 操作按项目能力执行**：没有 Git 仓库或远程时，保留清晰的进度日志；提交或推送前遵守用户的变更授权。
- **必须验证后再标记完成**：阅读代码、运行 dev server 或检查输出。不要信任假设。
- **维护既有进度文件**：在有实质进展且允许写入时更新项目现有日志；不为满足模板重复创建 progress.txt。
- **按依赖处理阻塞**：在 progress.txt 中记录受阻项、原因和恢复条件，暂停该项及依赖它的工作；先核查依赖关系，再继续独立且已授权的事项。依赖关系不明时先核实或询问，不擅自假定独立。用户要求整体暂停或存在影响全部工作的风险时，停止整体工作；不得把部分完成写成全部完成。

## 文件间关系

```
init.sh ──读取──→ feature_list.json (任务状态)
    │
    └──提示──→ progress.txt (历史上下文)

task.json ────→ 项目总览（里程碑、规则、文件清单）

AGENTS.md ────→ Agent 行为规范（引用 harness 规则）
```

## 引用

- [方法论详解](references/methodology.md) — 为什么用 harness、常见问题、最佳实践
- [模板文件](references/templates/) — 所有 harness 文件的空白模板
