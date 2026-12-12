# lu-skills

个人技能归档，分别提供 Codex 和 WorkBuddy 技能。需要哪个就安装哪个，不必导入整个仓库。

| 目录 | 内容 | 安装方式 |
| --- | --- | --- |
| [Codex](./codex-skills/README.md) | 42 个技能包，含 48 份 SKILL.md | 复制所需技能目录，保留脚本和参考资料 |
| [WorkBuddy](./workbuddy-skills/) | 71 个技能包 | Windows 使用 install-skills.cmd 或 install-skills.ps1，macOS/Linux 使用 install-skills.sh |

## 新增：五个中文工程技能

| 想解决的问题 | 选择技能 |
| --- | --- |
| 批量上传中断，哪些已生效、哪些不能重提？ | [自动化可靠性](./codex-skills/automation-reliability/SKILL.md) |
| 同类错误反复出现，如何用检查和回归测试防止复发？ | [经验固化](./codex-skills/structural-learning/SKILL.md) |
| 每周都重复对账，怎样变成可复用工具？ | [重复任务工具化](./codex-skills/automation-tool-builder/SKILL.md) |
| 长任务怎么记录证据、交接进度？ | [任务证据追踪](./codex-skills/task-evidence-tracker/SKILL.md) |
| 开发版和运行版不一致，该从哪里接手？ | [项目接手与追溯](./codex-skills/project-investigator/SKILL.md) |

## 安装 Codex 技能

以自动化可靠性为例，把整个 [automation-reliability](./codex-skills/automation-reliability/) 目录放进 Windows 的 %USERPROFILE%\.codex\skills 或 macOS/Linux 的 ~/.codex/skills。若同名目录已存在，先对比和备份，不直接覆盖。新建会话，输入：

> $automation-reliability 根据脱敏回执区分已完成、待核实和可评估续跑的记录。只给出计划，不重新提交。

根目录的安装脚本面向 WorkBuddy，不会替你安装 Codex 技能。下载或运行第三方脚本前，请自行审阅代码与依赖。

## 公开范围

这是精选发布版，不是个人环境的完整镜像。环境配置、账号凭据、私有业务资料、会话日志、缓存和本机安装状态不随包分发。第三方内容按各自许可使用。

[更新前的 Codex 归档](https://github.com/a8767/lu-skills/tree/ce692139c21e36ea86ad23a63ce50f4166629316/codex-skills) · [源码备份](./source-backups/)
