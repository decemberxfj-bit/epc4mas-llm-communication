# Research extension description

All source-file references in the following description refer to `nusmv/src/comm/` unless a full path is shown. This explanation is new packaging documentation; the research source bytes are unchanged from the locked working tree.

# 研究扩展职责及原MCTK能力边界

本研究版本为`MCTK-1.0.1-Research-Extension`，不是原MCTK官方发行版。此说明基于实际`build/m3-release/MCTK-1.0.1`源码静态阅读；科学实现与历史研究版本保持，不重新定义论文算法。

## 原有能力

原MCTK/NuSMV及其底层DD组件提供SMV解析、表达式求值、FSM、可达状态与BDD/ADD运算、CTL/LTL及知识计算基础。尤其原`CTLK_eval_K_bool_formula`知识内核不是本研究新写的；新增`Comm_Know`直接调用该既有函数。本轮完整保留原组件和各自通知，许可证安排遵循负责人决定，不改变原版权声明。

## 11个研究新增文件

| 文件 | 职责 |
|---|---|
| comm.c | 固定原始可达域上下文、动作条件转移、Enabled/Pre/非空AllPost、逻辑状态集合输出 |
| comm.h | 前驱/上下文公开接口 |
| commInt.h | 对原FSM、BDD/ADD、解析和全局状态的内部类型/接口连接 |
| commCmd.c | 状态表达式限制、参数解析及compute_comm_pre；原命令系统注册入口 |
| commEp.c | 固定域知识包装、KSafe、UCPre、Turn检查、BDD固定点层及有序单见证策略 |
| commEp.h | 发言者绑定、固定点层和认知前驱接口 |
| commEpCmd.c | knowledge/ksafe/ucpre/winning命令及证书命令注册链 |
| commCert.c | 首次进入层、全部合格Permit、rank、局部证书条件、动作诊断及原图/许可图导出 |
| commCert.h | 证书结构与接口 |
| commCertCmd.c | show_safe_actions/check_comm_action/export_comm_safe参数和原生命令入口 |
| comm.make | 6个C单元、4个头文件加入原包构建列表 |

其余7个原文件的兼容/注册/接口/安全修改也是完整研究版本的一部分，名单见同目录CHANGELOG.md。详细集成审查位于S3-A03-02内部审查包的reports/build_integration_findings.md，未纳入公开目录。不是只复制11个文件。

## 核心实现对应

1. `comm.c:23–29`使用原FSM可达状态和invariant形成`c->domain`，保存原认知域；随后验证闭合，而不是先裁剪后宣称闭合。该域不替换为固定点winning区域或许可后可达子图。
2. `Comm_BuildActionRelation:67–72`用后继动作标签限制原转移，区分当前已收消息与下一交付动作。`Comm_AllPostAction:92–105`显式与Enabled相交，空后继不能通过。
3. `commEp.c:6–12`将target限制到同一domain，并以`CTLK_eval_K_bool_formula(agent,c->domain,bounded)`复用原知识内核；KSafe先AllPost后知识，UCPre再与发言者Turn相交。
4. `commEp.c:59–105（Comm_Winning）`以BDD累积集合和指针相等求固定点，保存Z层；M2同时按给定顺序构造一个共享动作见证。
5. `commCert.c:17–21`计算首次进入F层；`Comm_Certificate:32–45`重新遍历所有层/发言者/动作，保留全部满足规定rank下降与知识条件的动作，不把M2首选动作掩码冒充完整Permit。
6. 证书条件涵盖初态覆盖、非终止许可覆盖、共同观察条件、严格下降构造以及成功端非空保持；输出原域、初态、Winning、RANK和SAFE集合。拒绝充分证书不是证明所有uniform策略不存在。
7. 导出将原图和许可图写成共同逻辑状态编号的SMV及边文本，供原checker或独立参照审阅。C本身不直接输出全部项目JSON；JSON后处理和Python检查器属于独立项目材料，不能把它们说成新增MCTK内核函数。

## 保证边界与复现边界

Permit的“完整”限定为指定固定原域、动作清单和首次进入rank判据。这里不是通用uniform策略的完备综合算法、全局最大许可策略或新的通用rank理论。

本实现拒绝IVAR，命令数组至多64项，显式导出最多4096个逻辑状态；这些是保留的工程接口条件，不是有限成功定理本身的规模上限。本轮没有扩大容量或改变算法。

原生离线证书不会保证网络服务、LLM内部生成过程、任意自然语言语义或真实学生学习效果。受控消息运行时、有限题库及LLM实验数据不因引擎整合自动包含进源码树。此包是源码集成与身份交付；本轮没有运行新构建或研究实验。

新增文件来源记录为本研究过程中产生的代码，包含AI辅助研究工作流；具体个人逐文件贡献没有从作者顺序或文件名推断。按负责人本次决定采用MCTK原有许可安排，第三方继续各自安排；任何来源说明均不替换原文件头。
