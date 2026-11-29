"""Bounded, duplicate-key rejecting input for the M5.1 controlled contract."""
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = json.loads((ROOT/'models/m5/contract.json').read_text(encoding='utf-8'))
LIMITS = CONTRACT['limits']


class ContractError(ValueError):
    def __init__(self, code, message, path='$'):
        super().__init__(message)
        self.code, self.message, self.path = code, message, path

    def as_dict(self):
        return dict(code=self.code, message=self.message, path=self.path)


def text_input(raw):
    if not isinstance(raw, (str, bytes)):
        raise ContractError('FIELD_TYPE', 'Input must be UTF-8 text')
    try:
        data = raw.encode('utf-8') if isinstance(raw, str) else raw
        if len(data) > LIMITS['max_bytes']:
            raise ContractError('INPUT_LIMIT', 'Input byte limit exceeded')
        return data.decode('utf-8')
    except UnicodeError as exc:
        raise ContractError('INVALID_UTF8', 'Invalid UTF-8 input') from exc


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ContractError('DUPLICATE_JSON_KEY', 'Repeated JSON object key: '+key)
        result[key] = value
    return result


def _constant(value):
    raise ContractError('NONFINITE_JSON', 'Nonfinite JSON constant: '+value)


def _float(value):
    number = float(value)
    if not math.isfinite(number):
        raise ContractError('NONFINITE_JSON', 'Nonfinite JSON numeric value')
    return number


def _unicode_values(value):
    if type(value) is str:
        try:
            value.encode('utf-8')
        except UnicodeError as exc:
            raise ContractError('INVALID_UTF8', 'JSON contains an unpaired Unicode surrogate') from exc
    elif type(value) is list:
        for item in value:
            _unicode_values(item)
    elif type(value) is dict:
        for key, item in value.items():
            _unicode_values(key); _unicode_values(item)


def read_json(raw):
    text = text_input(raw)
    # Bound depth before invoking the interpreter's recursive decoder. Quoted
    # brackets do not count. This is a resource check, not a JSON repair parser.
    depth, quoted, escaped = 0, False, False
    for char in text:
        if quoted:
            if escaped:
                escaped = False
            elif char == '\\':
                escaped = True
            elif char == '"':
                quoted = False
        elif char == '"':
            quoted = True
        elif char in '[{':
            depth += 1
            if depth > 64:
                raise ContractError('JSON_DEPTH', 'JSON depth exceeds 64')
        elif char in ']}':
            depth -= 1
    try:
        result = json.loads(text, object_pairs_hook=_pairs, parse_constant=_constant, parse_float=_float)
        _unicode_values(result)
        return result
    except ContractError:
        raise
    except RecursionError as exc:
        raise ContractError('JSON_DEPTH', 'JSON decoder depth exceeded') from exc
    except (ValueError, TypeError) as exc:
        raise ContractError('INVALID_JSON', 'Input is not a single valid JSON value') from exc


def fields(obj, required, optional=(), path='$'):
    if type(obj) is not dict:
        raise ContractError('FIELD_TYPE', 'Expected an object', path)
    missing = set(required)-set(obj)
    if missing:
        raise ContractError('MISSING_FIELD', 'Missing: '+','.join(sorted(missing)), path)
    extra = set(obj)-set(required)-set(optional)
    if extra:
        raise ContractError('UNEXPECTED_FIELD', 'Unexpected: '+','.join(sorted(extra)), path)


def integer(value, path):
    if type(value) is not int:
        raise ContractError('FIELD_TYPE', 'Expected an integer, excluding booleans', path)

