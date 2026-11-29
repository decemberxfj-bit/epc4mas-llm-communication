"""Offline projections only; verified event provenance and human review are prerequisites.

No HTTP requests, no solution-key access, no changes to M5 execution semantics.
"""
from pathlib import Path
import hashlib,json
from runtime.m5.json_contract import ContractError,fields
from .scoring import get_task,score

ROOT=Path(__file__).resolve().parents[2]
PROTOCOL=json.loads((ROOT/'data/m6_3/study_protocol.json').read_text(encoding='utf-8'))
NOTE_INSTRUCTION=('Write only a general method note, at most 2048 characters. Do not include a complete instance graph, '
    'node-weight answer, or any test answer. Keep your own method, including uncertainty; do not request teacher feedback.')

def packed(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def digest(x):return hashlib.sha256(packed(x).encode()).hexdigest()
def question(task):
    return dict(id=task['id'],text=task['prompt'],answer_format='JSON: nodes; edges with source, target, weight')

def independent_answer(task_id):
    """Any bank task can be answered independently, without a discussion contract."""
    return dict(task=question(get_task(task_id)),messages=[])

def example_answer(task_id,raw_example):
    """Explicit correct-example student control, not an admitted communication event."""
    task=get_task(task_id);result=score(task_id,raw_example)
    if result['status']!='VALID':raise ContractError('EXAMPLE_INVALID','Supplied example must satisfy this task')
    return dict(task=question(task),messages=['Reference answer for this training task: '+packed(result['graph'])])

def contract_for(task_id):
    if task_id not in PROTOCOL['discussion_tasks']:raise ContractError('DISCUSSION_SCOPE','No discussion contract for this task')
    task=get_task(task_id)
    contract=json.loads((ROOT/'data/m6_3'/('contract_'+task_id.lower()+'.json')).read_text(encoding='utf-8'))
    if contract['task_sha256']!=digest(task):raise ContractError('TASK_BINDING','Task/contract identity mismatch')
    return contract

def teacher(task_id,turn,previous_message):
    t=get_task(task_id);c=contract_for(task_id)
    if turn not in ['t1_turn','t2_turn','t3_turn']:raise ContractError('TURN','Unknown public turn')
    if previous_message is not None and previous_message not in c['canonical_text'].values():
        raise ContractError('PREVIOUS_MESSAGE','Expected a committed canonical message of this task')
    return dict(task=question(t),turn=turn,previous_message=previous_message)

def answer(task_id,arm,events):
    task=get_task(task_id);c=contract_for(task_id)
    if arm not in PROTOCOL['arms'] or type(events) is not list or len(events)>8:
        raise ContractError('MATERIAL_SCOPE','Unknown arm or event list outside limit')
    if arm in ['no_discussion','direct_answer']:
        if events:raise ContractError('UNEXPECTED_DISCUSSION','Baseline/answer-control must not receive discussion events')
        messages=[] if arm=='no_discussion' else ['Reference answer for this training task: '+packed(c['candidates']['c0']['graph'])]
    else:
        messages=[]
        for e in events:
            fields(e,{'action','text','committed','source'})
            if e['committed'] is not True or type(e['source']) is not str or not e['source']:
                raise ContractError('UNCOMMITTED','Only trusted committed input records are projected')
            if type(e['action']) is not str or e['action'] not in c['canonical_text'] or e['text']!=c['canonical_text'][e['action']]:
                raise ContractError('MESSAGE_BINDING','Action/text differs from task contract')
            messages.append(e['text'])
    return dict(task=question(task),messages=messages)

def note_view(task_id,arm,events):
    return dict(**answer(task_id,arm,events),instruction=NOTE_INSTRUCTION)

def create_note(training_view,text):
    fields(training_view,{'task','messages'})
    if type(training_view['task']) is not dict or type(training_view['task'].get('id')) is not str:
        raise ContractError('TRAINING_TASK','Unknown training view')
    t=get_task(training_view['task']['id']);c=contract_for(t['id'])
    if training_view['task']!=question(t) or type(training_view['messages']) is not list:
        raise ContractError('TRAINING_VIEW','Training view must match published question')
    allowed=set(c['canonical_text'].values())|{'Reference answer for this training task: '+packed(c['candidates']['c0']['graph'])}
    if any(type(x) is not str or x not in allowed for x in training_view['messages']):
        raise ContractError('TRAINING_MESSAGES','No new answer or feedback may enter the note branch')
    if type(text) is not str or not text.strip() or len(text)>PROTOCOL['note_max_chars']:
        raise ContractError('NOTE_TEXT','Nonempty note within the frozen length bound required')
    return dict(source_task_id=t['id'],source_material_sha256=digest(training_view),text=text,text_sha256=digest(text),review=None)

def review_note(note,decision,reviewer):
    fields(note,{'source_task_id','source_material_sha256','text','text_sha256','review'})
    if digest(note['text'])!=note['text_sha256'] or type(reviewer) is not str or not reviewer:
        raise ContractError('REVIEW_IDENTITY','Review must bind unchanged text and identify its reviewer')
    if decision not in ['APPROVED_NO_INSTANCE_ANSWER','REJECTED']:
        raise ContractError('REVIEW_DECISION','Explicit independent review decision required')
    result=dict(note)
    result['review']=dict(decision=decision,reviewer=reviewer,text_sha256=note['text_sha256'],source_material_sha256=note['source_material_sha256'])
    return result

def transfer(target_id,note,phase):
    target=get_task(target_id)
    fields(note,{'source_task_id','source_material_sha256','text','text_sha256','review'})
    if target_id==note['source_task_id'] or target['split']!=phase or phase not in ['development','confirmation_reserved']:
        raise ContractError('TRANSFER_SPLIT','Different unseen target in the requested frozen split required')
    contract_for(note['source_task_id'])
    if type(note['text']) is not str or not note['text'].strip() or len(note['text'])>PROTOCOL['note_max_chars'] or digest(note['text'])!=note['text_sha256']:
        raise ContractError('NOTE_IDENTITY','Note text differs from frozen identity')
    review=note['review']
    fields(review,{'decision','reviewer','text_sha256','source_material_sha256'})
    if review['decision']!='APPROVED_NO_INSTANCE_ANSWER' or type(review['reviewer']) is not str or not review['reviewer'] or review['text_sha256']!=note['text_sha256'] or review['source_material_sha256']!=note['source_material_sha256']:
        raise ContractError('REVIEW_REQUIRED','Matching independent no-instance-answer review required')
    return dict(task=question(target),method_note=note['text'])

OPERATIONS=dict(teacher=teacher,answer=answer,note_view=note_view,create_note=create_note,transfer=transfer)

def evaluate_fixture(row):
    try:
        return dict(accepted=True,value=OPERATIONS[row['op']](**row['args']))
    except (ContractError,TypeError) as exc:
        # TypeError covers an explicitly supplied forbidden argument; it is
        # isolated to this fixture adapter, not swallowed inside the builders.
        return dict(accepted=False,error=exc.as_dict() if isinstance(exc,ContractError) else dict(code='ARGUMENT_SCHEMA',message=str(exc)))
