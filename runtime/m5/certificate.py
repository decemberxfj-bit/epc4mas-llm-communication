"""Bind controlled messages to one verified original C certificate.

This is an immutable lookup/validation backend. It neither synthesizes a new
strategy nor commits communication events. The scheduler must later bind the
asserted current state to its actual committed history (M5.3).
"""
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType
import hashlib,json,os,subprocess,sys
from .json_contract import ROOT, ContractError
from .messages import ACTIONS, prepare_delivery


class CertificateError(ContractError):
    pass


def _inside(root, relative):
    path=(root/relative).resolve()
    if not path.is_relative_to(root):
        raise CertificateError('PATH_SCOPE','Path is outside the selected research root')
    return path


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _typed_key(fields):
    return tuple((k,type(v).__name__,v) for k,v in sorted(fields.items()))


@dataclass(frozen=True)
class OriginalState:
    sid: int
    fields: Mapping
    rank: int | None


@dataclass(frozen=True)
class CertifiedProposal:
    action: str
    text: str
    interpretations: tuple
    certificate_sha256: str
    source_sid: int
    next_sid: int
    rank_before: int
    rank_after: int
    scope: str = 'verified_original_C_certificate; prepared_not_committed'


class CertificateBinding:
    @classmethod
    def load(cls, root=ROOT, *, certificate_path=None):
        root=Path(root).resolve()
        try:
            spec=json.loads(_inside(root,'models/m5/certificate_binding.json').read_text(encoding='utf-8'))
        except (OSError,ValueError) as exc:
            raise CertificateError('BINDING_SCHEMA','Missing or invalid versioned binding') from exc
        if spec.get('version')!='m5.certificate.v1' or tuple(spec.get('actions',()))!=ACTIONS:
            raise CertificateError('BINDING_SCHEMA','Binding version/action library does not match the adapter')
        path=_inside(root,certificate_path if certificate_path is not None else spec['certificate_path'])
        try:
            with path.open('rb') as handle:
                data=handle.read(spec['max_certificate_bytes']+1)
        except OSError as exc:
            raise CertificateError('CERTIFICATE_MISSING','Certificate file is unavailable') from exc
        if len(data)>spec['max_certificate_bytes']:
            raise CertificateError('CERTIFICATE_LIMIT','Certificate exceeds bounded input size')
        digest=hashlib.sha256(data).hexdigest()
        if digest!=spec['certificate_sha256']:
            raise CertificateError('CERTIFICATE_HASH_MISMATCH','Certificate differs from the pinned C output')
        for relative,expected in spec['required_input_sha256'].items():
            try:
                valid=_sha(_inside(root,relative))==expected
            except OSError:
                valid=False
            if not valid:
                raise CertificateError('INPUT_IDENTITY','Required model/checker/contract input differs: '+relative)
        # The existing checker is an independent graph/rank/observation check.
        # Do not inherit PYTHONOPTIMIZE, which would disable its assertions.
        env=os.environ.copy();env.pop('PYTHONOPTIMIZE',None)
        argv=[sys.executable,'-X','utf8',str(_inside(root,spec['checker_path'])),'--file',str(path)]
        try:
            checked=subprocess.run(argv,cwd=root,env=env,stdin=subprocess.DEVNULL,
                 capture_output=True,timeout=spec['verifier_timeout_seconds'])
        except subprocess.TimeoutExpired as exc:
            raise CertificateError('VERIFIER_TIMEOUT','Independent certificate check timed out') from exc
        if checked.returncode!=0:
            raise CertificateError('CERTIFICATE_VERIFICATION','Independent certificate check failed')
        try:
            result=json.loads(checked.stdout.decode('utf-8'))
        except (UnicodeError,ValueError) as exc:
            raise CertificateError('CERTIFICATE_VERIFICATION','Invalid verifier output') from exc
        if result!=spec['checked_certificate']:
            raise CertificateError('CERTIFICATE_VERIFICATION','Verifier result differs from the fixed original case')
        cert=json.loads(data)
        if cert.get('case')!=spec['case']:
            raise CertificateError('BINDING_SCHEMA','Unexpected case')
        obj=cls()
        obj.certificate_sha256=digest
        obj._observation_fields=tuple(spec['observation_fields'])
        obj._turn_agents=MappingProxyType(dict(spec['turn_agents']))
        obj._states=MappingProxyType({int(s):OriginalState(int(s),MappingProxyType(dict(v['fields'])),v['rank'])
                                      for s,v in cert['states'].items()})
        obj._initial=tuple(cert['initial'])
        first=obj._states[obj._initial[0]].fields
        obj._field_types=MappingProxyType({k:type(v) for k,v in first.items()})
        obj._state_index=MappingProxyType({_typed_key(s.fields):s for s in obj._states.values()})
        obj._original=frozenset(tuple(e) for e in cert['original_edges'])
        obj._permitted=frozenset(tuple(e) for e in cert['permitted_edges'])
        allowed={int(s):tuple(a for a in ACTIONS if a in values) for s,values in cert['allowed'].items()}
        observations={};classes={}
        for sid,state in obj._states.items():
            key=tuple(state.fields[k] for k in obj._observation_fields)
            classes.setdefault(key,[]).append(sid)
            if key in observations and observations[key]!=allowed[sid]:
                raise CertificateError('OBSERVATION_INCONSISTENT','Permission differs inside an original observation class')
            observations[key]=allowed[sid]
        obj._allowed=MappingProxyType(observations)
        obj._classes=MappingProxyType({key:tuple(sorted(ids)) for key,ids in classes.items()})
        posts={}
        for s,a,t in obj._original:
            posts.setdefault((s,a),set()).add(t)
        if any(len(v)!=1 for v in posts.values()):
            raise CertificateError('NONDETERMINISTIC_BACKEND','This version requires a unique modeled post-state')
        obj._posts=MappingProxyType({key:next(iter(values)) for key,values in posts.items()})
        obj.verification=MappingProxyType(dict(argv=tuple(argv),returncode=checked.returncode,
             stdout=checked.stdout.decode('utf-8'),stderr=checked.stderr.decode('utf-8'),
             stdin='DEVNULL',timeout_seconds=spec['verifier_timeout_seconds']))
        return obj

    @property
    def initial_states(self):
        return tuple(self._states[s] for s in self._initial)

    def state_for_fields(self, fields):
        if (not isinstance(fields,Mapping) or set(fields)!=set(self._field_types) or
                any(type(fields[k]) is not kind for k,kind in self._field_types.items())):
            raise CertificateError('STATE_FIELDS','State needs all original fields with exact types')
        state=self._state_index.get(_typed_key(fields))
        if state is None:
            raise CertificateError('UNKNOWN_STATE','State is outside the original reachable domain')
        return state

    def allowed_for_observation(self, observation):
        if (not isinstance(observation,Mapping) or set(observation)!=set(self._observation_fields) or
                any(type(observation[k]) is not self._field_types[k] for k in self._observation_fields)):
            raise CertificateError('OBSERVATION_FIELDS','Use the complete original observable fields')
        key=tuple(observation[k] for k in self._observation_fields)
        if key not in self._allowed:
            raise CertificateError('UNKNOWN_OBSERVATION','Observation has no world in the original domain')
        return self._allowed[key]

    def allowed_for_state(self, state):
        current=self.state_for_fields(state)
        return self.allowed_for_observation({k:current.fields[k] for k in self._observation_fields})

    def permits(self, state, action):
        if type(action) is not str or action not in ACTIONS:
            raise CertificateError('UNKNOWN_ACTION','Action is outside the full original library')
        return action in self.allowed_for_state(state)

    def prepare(self, raw, *, state, speaker):
        current=self.state_for_fields(state)
        if current.fields['terminated']:
            raise CertificateError('TERMINATED','No new message after communication termination')
        if speaker!=self._turn_agents.get(current.fields['turn']):
            raise CertificateError('WRONG_TURN','Speaker does not own the current original turn')
        permitted=self.allowed_for_state(current.fields)
        prepared=prepare_delivery(raw,current.fields['last_action'],permitted)
        nxt=self._posts.get((current.sid,prepared.action))
        if nxt is None or (current.sid,prepared.action,nxt) not in self._permitted:
            raise CertificateError('CERTIFICATE_EDGE','Prepared action has no original permitted edge')
        successor=self._states[nxt]
        if current.rank is None or successor.rank is None or not 0<=successor.rank<current.rank:
            raise CertificateError('CERTIFICATE_PROGRESS','Prepared action lacks strict certificate progress')
        return CertifiedProposal(prepared.action,prepared.text,prepared.interpretations,
                self.certificate_sha256,current.sid,nxt,current.rank,successor.rank)
