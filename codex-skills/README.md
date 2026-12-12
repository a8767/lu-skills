# Codex 技能索引

42 个顶层技能包，含 48 份 SKILL.md。下列链接指向技能说明；安装时复制完整顶层目录，不要只复制单个文件。平台子目录按实际客户端选择。

## 中文工程技能

参考 [pstack](https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack/skills) 的工作方法，针对 Codex 重写。各目录附 MIT 授权说明。不要求安装 Cursor、配置多模型或上传会话。

- [automation-reliability](./automation-reliability/SKILL.md) — 自动化可靠性
- [automation-tool-builder](./automation-tool-builder/SKILL.md) — 重复任务工具化
- [project-investigator](./project-investigator/SKILL.md) — 项目接手与追溯
- [structural-learning](./structural-learning/SKILL.md) — 经验固化
- [task-evidence-tracker](./task-evidence-tracker/SKILL.md) — 任务证据追踪

两个可选工具仅使用 Python 标准库。在对应技能目录中运行，输入示例及返回码见各自 SKILL.md。

- python scripts/reconcile.py input.jsonl：只读分流，不会提交业务操作。
- python scripts/evidence.py events.jsonl result.tsv：仅新建表格，不覆盖现有文件；请先脱敏。

## 业务、创作及桌面工具

shijing-paper-zine 和 storefront-to-brand-system 设置为显式调用。影刀和选题包保留平台子目录。

- [aihot](./aihot/SKILL.md)
- [apimart-image-gen](./apimart-image-gen/SKILL.md)
- [china-ecommerce-analytics](./china-ecommerce-analytics/SKILL.md)
- [cover-skill](./cover-skill/SKILL.md)
- [gpt-image-2-style-library](./gpt-image-2-style-library/SKILL.md)
- [hy-3d-gen](./hy-3d-gen/SKILL.md)
- [khazix-writer](./khazix-writer/SKILL.md)
- [markitdown](./markitdown/SKILL.md)
- [multi-agent-image](./multi-agent-image/SKILL.md)
- [shadowbot-cli/mac](./shadowbot-cli/mac/SKILL.md)
- [shadowbot-cli](./shadowbot-cli/SKILL.md)
- [shadowbot-cli/信创](./shadowbot-cli/信创/SKILL.md)
- [shijing-paper-zine](./shijing-paper-zine/SKILL.md)
- [storage-analyzer](./storage-analyzer/SKILL.md)
- [storefront-to-brand-system](./storefront-to-brand-system/SKILL.md)
- [task-harness](./task-harness/SKILL.md)
- [twitter-monitor](./twitter-monitor/SKILL.md)
- [video-downloader](./video-downloader/SKILL.md)
- [viral-topic/bilibili-viral-topic](./viral-topic/bilibili-viral-topic/SKILL.md)
- [viral-topic](./viral-topic/SKILL.md)
- [viral-topic/wechat-viral-topic](./viral-topic/wechat-viral-topic/SKILL.md)
- [viral-topic/x-viral-topic](./viral-topic/x-viral-topic/SKILL.md)
- [viral-topic/youtube-viral-topic](./viral-topic/youtube-viral-topic/SKILL.md)

## 上下文工程与评估

源自 [Agent Skills for Context Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/skills)，附 MIT 许可证。示例脚本可能另需依赖。当前 harness-engineering 是 Agent 运行框架设计指南，不是旧版 Claude 初始化脚手架。

- [advanced-evaluation](./advanced-evaluation/SKILL.md)
- [bdi-mental-states](./bdi-mental-states/SKILL.md)
- [compaction-control-profiling](./compaction-control-profiling/SKILL.md)
- [context-compression](./context-compression/SKILL.md)
- [context-degradation](./context-degradation/SKILL.md)
- [context-fundamentals](./context-fundamentals/SKILL.md)
- [context-optimization](./context-optimization/SKILL.md)
- [evaluation](./evaluation/SKILL.md)
- [filesystem-context](./filesystem-context/SKILL.md)
- [harness-engineering](./harness-engineering/SKILL.md)
- [hosted-agents](./hosted-agents/SKILL.md)
- [instruction-surface-security](./instruction-surface-security/SKILL.md)
- [latent-briefing](./latent-briefing/SKILL.md)
- [long-horizon-prompting](./long-horizon-prompting/SKILL.md)
- [memory-systems](./memory-systems/SKILL.md)
- [multi-agent-patterns](./multi-agent-patterns/SKILL.md)
- [project-development](./project-development/SKILL.md)
- [self-improvement-loops](./self-improvement-loops/SKILL.md)
- [self-managed-context](./self-managed-context/SKILL.md)
- [tool-design](./tool-design/SKILL.md)

## 版本说明

旧版 Firecrawl CLI 技能不再随本目录重复分发。需要时请从 [Firecrawl 官方仓库](https://github.com/firecrawl/cli) 核对当前安装方式。过往目录可查阅[清理前快照](https://github.com/a8767/lu-skills/tree/ce692139c21e36ea86ad23a63ce50f4166629316/codex-skills)。
