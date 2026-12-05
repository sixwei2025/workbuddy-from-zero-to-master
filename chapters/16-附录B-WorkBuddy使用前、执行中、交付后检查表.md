# 附录 B｜WorkBuddy 使用前、执行中、交付后检查表（含 Skill 选择与延伸阅读）

> 摘自开源电子书《一本书入门和精通 Workbuddy》（袁六伟 著 · 出版修订版 v2.0）｜[返回全书目录](../README.md)

附录 B

WorkBuddy 使用前、执行中、交付后检查表

这份检查表不是要求每个小任务都逐项打勾。任务风险越高、材料越重要、动作越难恢复，使用越完整。第一
次做某类工作时建议全部检查，流程稳定后再把固定项写入任务卡或 Skill。

一

使用前

1. 目标
• 我能用一句话说明最终要解决什么问题。
• 我知道成果给谁使用，以及对方看完要做什么。
• 大任务已经拆成可以单独验收的步骤。
• 我没有把“看起来很厉害”当成任务目标。

2. 材料
• 材料已经放入独立工作空间。
• 重要文件有原始备份，WorkBuddy 只处理副本。
• 已明确事实材料、规则材料、参考样本和背景材料。
• 关键文件名称能看出版本与状态。
• 扫描件、音视频、压缩包和在线文档已经确认能够读取。
• 不需要的个人与客户信息已经移除或脱敏。

3. 边界
• 已写明不得修改、删除、覆盖、上传或发送的内容。
• 无法判断时的处理方式已经规定为待确认、列候选或暂停询问。
• 工作空间范围清楚，不授权宽泛根目录。
• 涉及外部模型、Skill 或连接器时，已了解数据流向。
• 涉及法律、医疗、金融、劳动和其他高风险判断时，已安排专业人员复核。

---

4. 交付
• 文件格式、名称和保存位置明确。
• 主成果之外是否需要材料清单、变更记录、未完成项和检查说明已经说明。
• 交付物数量清楚，不接受只给教程或口头总结。

5. 验收
• 可以用数字、字段、结构、来源、页数或实际动作检查结果。
• 已准备抽查样本或答案底稿。
• 需要渲染、预览、打开或运行的成果，安排了真实检查。
• 公开内容有身份、数据、隐私、平台和版权检查。

二

执行中
• WorkBuddy 实际找到的材料数量与预期一致。
• Plan 中没有超出范围的删除、覆盖、发送或系统修改。
• 遇到权限确认时，检查操作类型、目标路径和影响范围。
• 出现循环、长时间无进展、费用异常或重复报错时及时停止。
• 中断前记录当前状态和已生成文件，不盲目清空重来。
• 追加要求只针对差距，不让它无必要整份重写。
• 关键假设与待确认项持续可见，没有被后续文字掩盖。

三

交付后

1. 文件
• 所有约定交付物实际存在。
• 文件名、路径和数量与清单一致。
• 文件能够打开、解压、运行或预览。
• 原始材料仍然存在，没有发生未授权改动。

2. 事实
• 人名、日期、价格、金额、版本和来源抽查通过。

---

• 研究结论能回到原始页面或报告位置。
• 数据汇总能回到原始行和计算口径。
• 没有把假设、预测或营销说法写成确定事实。

3. 可用性
• 文档层级、表格、分页和字体正常。
• 幻灯片无溢出、缺字、变形和不可读图表。
• 网页在手机与电脑上检查，按钮和表单可用。
• 文件整理前后总数一致，冲突和跳过项有记录。

4. 安全
• 公开文件不包含密钥、私人路径、通知、客户信息和工作批注。
• 外部发送的对象、正文、附件和权限由人最终确认。
• 临时完全访问已经关闭，不需要的连接器已经停用。
• 交付包排除了缓存、原始工作稿和无授权素材。

5. 复盘
• 记录实际耗时、人工操作、等待、返工和费用。
• 记录失败层级和修复方法。
• 判断下次保持任务卡、升级模板、制作 Skill 或进入自动化。
• 真实案例如果准备公开，已取得授权并制作独立对外发布稿。

---

附录 D
一

Skill 选择、安装与自制指南

来源

记录 Skill 名称、发布者、官方网站或 GitHub 仓库、许可证、版本、发布日期、最后更新时间和下载方式。
来源无法追踪、只提供压缩包且没有说明的 Skill，默认不进入真实工作环境。

二

触发范围

检查描述是否清楚说明什么时候调用，是否可能因为过于宽泛而误触发。一个名为“办公助手”、描述为“处
理所有工作”的 Skill，很难判断它何时介入，也容易与其他能力冲突。

三

文件权限

列出它读取、创建、修改、移动和删除的路径。检查是否需要访问工作空间外、用户根目录、系统目录、配置
文件、浏览器资料或凭据。优先把范围缩到任务目录，删除能力单独确认。

四

外部通信

列出

API、域名、模型、MCP、数据库和通知通道。说明发送哪些数据、使用什么身份、是否计费、是否保

留日志、怎样撤销。任何“匿名统计”也应明确内容与开关。

五

脚本与依赖

检查 Skill 附带的脚本语言、安装命令、依赖包和运行方式。关注会下载远程脚本、使用管理员权限、修改系
统配置、启动常驻服务或写入广泛目录的行为。无法理解时，在隔离环境测试或请专业人员审核。

六

输入与输出

确认需要什么材料，生成哪些文件，默认保存在哪里，是否覆盖同名文件，失败时留下什么。输出只在对话中
出现、没有实际文件和核对的 Skill，不适合作为交付能力。

七

安全边界

检查是否明确禁止虚构、误删、越权、未经确认外发和泄露凭据。高风险动作是否要求用户确认，是否提供预
览、日志与回退。

---

八

测试集

至少准备一个正常样本、一个缺失信息样本、一个冲突样本、一个异常格式样本和一个权限不足样本。测试不
仅看成功结果，还看 Skill 是否在该停的时候停。

九

版本管理

记录当前通过测试的版本和哈希或发布标签。升级前阅读变更，升级后重跑测试集。保留上一个稳定版本和停
用办法。企业 Skill 指定负责人和复审日期。

十

作出安装决定

综合考虑来源是否清楚、权限是否克制、方法是否易懂、成果是否完整、异常能否处理、操作能否撤回以及项
目是否仍在维护。只要发现未经说明的高风险脚本、凭据上传或大范围删除，就应停止安装，不要被下载量和
好评冲淡警惕。

---

附录 F

官方资料与 GitHub 延伸阅读

WorkBuddy 官方
• 产品简介：https://www.workbuddy.cn/docs/workbuddy/Overview
• 第一个任务：https://www.workbuddy.cn/docs/workbuddy/FirstTask
• 新建任务栏：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/
Function-Description/Task-Bar
• 任务对话：https://www.workbuddy.cn/docs/workbuddy/Conversation
• 结果查看：https://www.workbuddy.cn/docs/workbuddy/Results
• 默认权限与安全沙箱：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-toExpert-Guide/Function-Description/Permission-Modes
• 模型配置：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/
Function-Description/Model
• 技能：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/
Function-Description/Skills-Market
• 专家中心：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/
Function-Description/Expert-Center
• 连接器：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/
Function-Description/Connector
• 自动化：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/
Function-Description/Automation-Guide
• 腾讯文档资料库：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-ExpertGuide/Function-Description/Knowledge-Base/Tencent-Doc
• 定价：https://www.workbuddy.cn/docs/workbuddy/Pricing
• 更新日志：https://www.workbuddy.cn/docs/workbuddy/Changelog
官方文档用于了解当前功能与使用方式。营销页面中的用户评价、效率和行业地位属于产品方表述，阅读时应
与具体功能说明区分开来。

---

腾讯集团与腾讯云
• 腾讯云首发效率智能体工具集，2026-06-05：https://www.tencent.com/zh-cn/tencent-clouddebuts-productivity-agent-suite-creating-a-new-gateway-to-ai-for-users-and-enterprises/
• 腾讯面向全球市场推出全新 AI 工具及企业解决方案，2026-05-28：https://www.tencent.com/
zh-cn/articles/2202341.html
• 腾讯云代码助手功能入门：https://cloud.tencent.com/document/product/1749/104569
集团新闻稿适合确认发布时间、官方定位和产品组合，不应由此推导具体个人或企业成绩。

GitHub 与开放规范
• Agent Skills 规范与文档：https://github.com/agentskills/agentskills
• Model

Context

Protocol

规范与文档：https://github.com/modelcontextprotocol/

modelcontextprotocol
• MCP 官方组织与 SDK：https://github.com/modelcontextprotocol
• 腾讯云 CloudBase MCP：https://github.com/TencentCloudBase/CloudBase-MCP
• 腾讯云 CloudBase Skills：https://github.com/TencentCloudBase/cloudbase-skills
• GitHub Spec Kit：https://github.com/github/spec-kit
• Spec Kit 支持的工具集成：https://github.github.com/spec-kit/reference/integrations.html
阅读 GitHub 仓库时，不只看首页。检查许可证、最近提交、发布版本、问题区、安全说明和贡献者。星标
数量可以说明关注度，不能证明代码安全或适合你的环境。

其他工具官方资料
• OpenAI Codex 学习资料：https://openai.com/academy/working-with-codex/
• OpenAI 产品帮助与项目文件夹权限：https://help.openai.com/en/articles/20001275/
• Cursor Rules：https://docs.cursor.com/context/rules
• Cursor MCP：https://docs.cursor.com/context/model-context-protocol
工具对比应参考同一时期的官方资料，并使用相同材料完成相近任务。产品版本、权限和任务难度不同，仅凭
一次演示很难得出可靠结论。
