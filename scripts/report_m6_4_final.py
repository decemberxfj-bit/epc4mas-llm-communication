"""Render the verified descriptive M6.4 results as a reader-facing Markdown report."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results/m6/m6-4-final-analysis01'
NAMES={'no_discussion':'无教师讨论','direct_answer':'直接给正确示例','raw':'原通信规则','posthoc':'事后标记','full_with_template':'完整检查＋程序模板','full_without_template':'完整检查，无程序模板'}
ARMS=list(NAMES)
def main():
    a=json.loads((OUT/'analysis.json').read_text(encoding='utf-8'))
    assert json.loads((OUT/'verification.json').read_text(encoding='utf-8'))['status']=='PASS'
    report=ROOT/'docs/M6_4_FINAL_REPORT.md';assert not report.exists()
    def gt(scope):
        lines=['| 组别 | 计划单元 | 原题 有效/无效/未知 | 可用且获批笔记 | 新题 有效/无效/未知/未测 | 预定新题槽位 |','|---|---:|---|---:|---|---:|']
        for arm in ARMS:
            g=a['by_group'][scope+'/'+arm]
            original='/'.join(str(g.get('original_'+s,0)) for s in ['VALID','INVALID','UNKNOWN'])
            target='/'.join(str(g.get('transfer_'+s,0)) for s in ['VALID','INVALID','UNKNOWN'])
            missing=sum(g.get('transfer_'+s,0) for s in ['NOT_TESTED_NOTE','NOT_TESTED_REVIEW'])
            lines.append(f"|{NAMES[arm]}|{g['units']}|{original}|{g['approved_notes']}|{target}/{missing}|{g['planned_target_slots']}|")
        return '\n'.join(lines)
    formal=['| 组别 | 通信成功/适用单元 | 中断 | 教师提交消息 | 程序提交消息 | 使用程序的单元 | 教师自主完成 |','|---|---|---:|---:|---:|---:|---:|']
    for arm in ARMS:
        g=a['by_group']['all120/'+arm];app=g['units']-g.get('communication_NOT_APPLICABLE',0)
        formal.append(f"|{NAMES[arm]}|{str(g.get('communication_FORMAL_SUCCESS',0))+'/'+str(app) if app else '不适用'}|{g.get('communication_INTERRUPTED',0)}|{g['teacher_messages']}|{g['program_messages']}|{g['units_with_program']}|{g['autonomous_success']}|")
    def subtable(filename,dimension):
        rows=json.loads((OUT/filename).read_text(encoding='utf-8'))
        lines=['| '+dimension+'（主要114分区） | 无讨论 | 直接示例 | 原通信 | 事后标记 | 完整＋模板 | 完整无模板 |','|---|---|---|---|---|---|---|']
        for key in sorted({r[dimension] for r in rows if r['scope']=='primary114'}):
            cells=[]
            for arm in ARMS:
                r=next(r for r in rows if r['scope']=='primary114' and r[dimension]==key and r['arm']==arm)
                cells.append(f"{r['VALID']}/{r['planned']} ({r['INVALID']},{r['UNKNOWN']},{r['NOT_TESTED_NOTE']+r['NOT_TESTED_REVIEW']})")
            lines.append('|'+key+'|'+'|'.join(cells)+'|')
        return '\n'.join(lines)
    pairs=['| 左组 − 右组 | 计划配对 | 双方三题均可判 | 排除配对 | 有效图数差总和 | 每对平均差 |','|---|---:|---:|---:|---:|---:|']
    select={('no_discussion','direct_answer'),('no_discussion','full_with_template'),('raw','full_with_template'),('posthoc','full_with_template'),('full_with_template','full_without_template')}
    for p in a['pair_summaries']:
        if p['scope']=='primary114' and (p['left'],p['right']) in select:
            mean='不可算' if p['mean_difference_per_unit'] is None else f"{p['mean_difference_per_unit']:.4f}"
            pairs.append(f"|{NAMES[p['left']]} − {NAMES[p['right']]}|{p['planned_pairs']}|{p['complete_pairs']}|{p['excluded_pairs']}|{p['sum_valid_count_difference']}|{mean}|")
    request_rows=['| 角色 | 请求记录 | 响应/关闭代码 | 已报输入/输出token | 缺usage记录 |','|---|---:|---|---|---:|']
    for role,r in a['requests'].items():
        usage=r['reported_tokens'];request_rows.append(f"|{role}|{r['records']}|{json.dumps(r['codes'],ensure_ascii=False)}|{usage['input_tokens']}/{usage['output_tokens']}|{r['missing_usage']}|")
    totals=a['slots'];valid=totals.get('VALID',0);invalid=totals.get('INVALID',0);unknown=totals.get('UNKNOWN',0);missing=totals.get('NOT_TESTED_NOTE',0)
    allgroups=[a['by_group']['all120/'+arm] for arm in ARMS]
    original={s:sum(g.get('original_'+s,0) for g in allgroups) for s in ['VALID','INVALID','UNKNOWN']}
    full=a['by_group']['primary114/full_with_template'];none=a['by_group']['primary114/no_discussion']
    source=a['source_run']
    units=json.loads((OUT/'units.json').read_text(encoding='utf-8'))
    q0=[u for u in units if u['source']=='Q0' and u['arm']=='no_discussion']
    q0counts={s:sum(u['original']==s for u in q0) for s in ['VALID','INVALID','UNKNOWN']}
    text=f'''# M6.4完整真实实验：结果、解释与复现

**真实队列已结束。120个原题单元全部处理；116份可用笔记由用户本人逐份批准，348次新题请求全部处理，原360槽位完整保留。新题{valid}份图满足全部约束、{invalid}份不满足、{unknown}份不可评价；另{missing}槽位因笔记不可用未测。有限通信成功16/80，16次均使用程序模板，教师自主完成0。**

这些是本次GLM-5.3教师与内网deepseek-v4.1-flash学生、四道源题及冻结目标上的描述结果。图正确不等于学生学会，通信形式成功也不等于学生答案正确。M6.4的真实数据与描述分析完成后，M6整体仍待M6.5综合评价。

## 从哪里读

[逐步命令和复现指导](../scripts/M6_4_FINAL_COMMANDS.md)、[分析规则](M6_4_ANALYSIS_PROTOCOL.md)、[分析与分区摘要](../results/m6/m6-4-final-analysis01/analysis.json)、[360槽位明细](../results/m6/m6-4-final-analysis01/slots.csv)、[120单元明细](../results/m6/m6-4-final-analysis01/units.csv)、[独立复核](../results/m6/m6-4-final-analysis01/verification.json)。最终真实段为[{source}](../results/m6/{source}/summary.json)，前序每次恢复的原话、失败和命令均保留。

## 实际做了什么

沿用四源题×五区组×六条件的120单元顺序，各单元独立进行原题回答与笔记生成。笔记生成看原题及实际讨论材料，不看原题答卷、评分或迁移题；因此这里的笔记不是对同一次作答过程的记忆读取。全部原题与笔记处理后，用户逐份审查116份原样笔记；新题每次另开上下文，只看该目标公开题目及同一份获批笔记，不看原讨论、源题答案或其他目标答案/反馈。没有更新模型参数。

两份旧V1笔记及两份V2笔记不可用，其12目标槽位不补做；其余348个免费内网新题请求不重试。所有网络、超时、重启导致的未知结果保留；本轮最后先恢复2542，再恢复2584，均依用户具体确认、旧失败UNKNOWN、不重发，最终全部预定队列完成。

无讨论组只有题目；直接示例组另有一个正确图；原通信和事后标记也受有限字段、图目录及动作可执行性约束，并非自由自然语言对话。完整两组进一步在提交前检查全解释的认知进展许可；只有带模板组可在两次普通语义拒绝后，由程序选择一条获准规范消息。服务故障先暂停，不能用模板遮盖。

按原笔记版本衔接规则，120全部结果、118 V2及19个完整区组的114单元分别分析；过渡首区组不进入主要114。V2衔接和本次细化分析发生在已有部分数据之后，不能追认为研究开始前预注册。模型、题目、原评分、六组及原分区未按后续成绩更改。

## 主要114单元：原题与新题

以下“有效/无效/未知”对应VALID/INVALID/UNKNOWN。新题最后一位“未测”保持在计划分母内；不能将它或UNKNOWN算作学生答错，也不能悄悄删掉。每个组19单元、57目标槽位，同笔记三题不是三名独立学生。

{gt('primary114')}

在主要分区，完整＋模板组有{full.get('transfer_VALID',0)}/{full['planned_target_slots']}个预定新题图有效，无讨论组为{none.get('transfer_VALID',0)}/{none['planned_target_slots']}；两者各自的未知/未测见表。这个计数不能单独建立模板或形式检查导致迁移改善的因果结论。原题总体为{original['VALID']}VALID、{original['INVALID']}INVALID、{original['UNKNOWN']}UNKNOWN；原题表现与笔记辅助新题表现分别测量，不能用示例题答对代替一般方法掌握。

## 通信成功来自谁

原始Q0在无讨论条件的五次原题结果为{q0counts['VALID']}VALID、{q0counts['INVALID']}INVALID、{q0counts['UNKNOWN']}UNKNOWN，未出现五次均有效的稳定裸解情形；部分新题有效不等于模型已能稳定裸解Q0。

{chr(10).join(formal)}

四个通信条件共80单元，16FORMAL_SUCCESS/64INTERRUPTED；控制条件无通信模型，不记为通信失败。实际提交65条消息：30条教师模型、35条程序模板。16个形式成功都含模板，全教师自主完成0；程序消息占35/65仅是已提交消息的描述比例，同一条消息不能当独立实验单元。

完整组成功说明，在本次有限契约和执行绑定内，获准消息路径能够按证书到达形式代理目标；它不证明LLM教师能自主持续生成获准发言，更不把Goal_proxy当作真实学生知识。原通信/事后/无模板组的大量中断，暴露了本配置下候选发言与有限目录/协议的适配问题，不能仅归因于认知规则，也不能把所有拒绝说成教师图论答案错误。

## 逐源题、逐目标题及区组比较

以下单元格是“有效图/计划槽位 (无效,未知,未测)”，给出实际任务分母。完整源题×目标题×组别数据见[交叉表](../results/m6/m6-4-final-analysis01/scope_source_target_arm.csv)；全部及V2分区也在CSV中。

{subtable('scope_source_arm.json','source')}

{subtable('scope_target_arm.json','target')}

同源题/区组的六组使用相同三个目标。仅双方三题均为VALID/INVALID时，比较单元的有效图数（0—3）；差值为左组减右组，正数只表示左组本次更多有效图。UNKNOWN或未测造成的配对排除数量保留，不强行补零，也不把完整配对推广到缺失单元。

{chr(10).join(pairs)}

全部45个分区×组对摘要和逐区组记录在analysis.json及[pair_details.csv](../results/m6/m6-4-final-analysis01/pair_details.csv)。不做显著性、等效或独立学生区间声明。反复使用同一模型、温度0、同题及相同笔记，不支持把360槽位当360个独立学生样本。

## 笔记与缺失的含义

116份已批准笔记只有{a['unique_note_texts']}种不同原文；按文本摘要归并及跨组来源保留在analysis.json/note_hash_groups。重复原文说明不同组实际提供给新题的材料可能相同，不能把116份当116种方法或116名学生。批准仅表示用户本人认定不含来源实例答案；不保证笔记方法正确，也不保证人工完备识别隐含泄漏。

4份不可用笔记对应12槽位NOT_TESTED_NOTE：Q0-b1-full_with_template、Q0-b1-raw、D4_03-b3-full_with_template、D4_03-b5-direct_answer。旧两份不补做，V2两份也不重试。所有UNKNOWN请求、时间和代码均见原始calls及slots；接口错误不能解释为学生推理失败。

## 请求、用量、费用与等待变更

{chr(10).join(request_rows)}

总计{sum(r['records'] for r in a['requests'].values())}条请求记录，其中包括一条重启后无持久响应、具名关闭的历史UNRESOLVED_CLOSED；记录、派发标记、正常HTTP返回和有效图不是同一个数量。已报用量按规范化usage优先，否则读取原始提供方JSON，避免将截断响应已报token漏计或重复计数；缺usage不当已知零消耗。

教师最坏费用预留仍{a['reserved_CNY']}元，低于原180元授权；这不是实际账单。内网学生按用户说明免费。沿用原创建时间及2026-10-21 14:46:21.436318截止，包含所有暂停和人审，没有再获得48小时。

原前63条账本记录保留各自旧设置；之后新教师请求才采用用户要求的HTTP300秒/外层305秒，输出上限4096不改。学生原题/新题仍30/35秒，V2笔记120/125秒，相邻学生请求至少10秒。历史睡眠/调度相关异常使一次35秒保护约2967秒才返回，不能将配置等待值冒称所有场景的硬墙钟保证。VPN故障/重启与超时、截断分别保留；不能将所有失败归结为模型能力。

## 对研究目标的含义与边界

本次支持两项具体事实：已有有限通信证书能够与真实候选发言检查、提交来源和路径进展绑定；同时，当前配置的通信完成明显依赖程序模板，真实教师自主完成能力未得到支持。学生原题、获批笔记和新题图可以在隔离的信息条件下分别测量，数据保留了错误与不可评价情形。

本次不能证明一般自然语言解释集合被完备覆盖，不能把四个有限源题证书直接用于新目标题或LLM学习过程，也不能据此宣布学生学会图论或方法普遍改善教学。教师只看任务、轮次和上一条消息；有限图目录之外的正确表达仍可能不被接受。这些前提和失败条件应与积极结果一起进入论文。

M6.4本步没有重新执行MCTK/C/CTL；沿用[M6.3四个形式原型和证书](M6_3_FORMAL_PREPARATION_REPORT.md)。实际新模型检测和规模证据在[M6.2](M6_2_REPORT.md)。通信事件/证书回放、API结果评分和新题实验分别说明其证据范围。

## 复核、复现与下一步

最终真实段独立复核全部目标顺序、输入边界、116人审屏障、旧失败不重发、10秒间隔、预算及原期限；120单元非transfers部分和80通信库保持。新分析从原始响应重新评分120原题和348新题，以内存SQL独立核算分组、12缺失槽位及配对，结果PASS。分析输入SHA及代码身份在input_identity.json。

复现包保留版本化输入、实际确认、全部尝试/失败、原始HTTP和SQL/JSON；省略密钥、正式可变库、所有SQLite二进制和旧ZIP，继承缺席身份声明。读者无需VPN、密钥或MCTK二进制，按命令页在新目录重新分析和核对。新目录与最终包实测记录在results/m6/m6-4-final-reader01-validation及m6-4-final-final-package-validation01；只有这些实际PASS后才将M6.4标为完成。离线重评分零新HTTP/模型/模拟/C/CTL，不保证重问模型相同输出或认证缺席来源/干净C重建。

后续为既定M6.5：把方法定义、算法、MCTK实现、M0—M5与M6各层证据串成论文可引用的综合评价，同时明确支持/不支持的结论。无需为本批结果再申请模型费用；不在本步擅自更换模型、扩大样本或修改方法以适配成绩。
'''
    report.write_text(text,encoding='utf-8',newline='\n')
    print(json.dumps(dict(status='WRITTEN',report=str(report),new_HTTP=0),ensure_ascii=False))
if __name__=='__main__':main()
