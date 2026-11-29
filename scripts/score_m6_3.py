"""Score one supplied graph for a frozen task; stdin is never read."""
from pathlib import Path
import argparse,json,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from runtime.m6_3.scoring import score
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--task',required=True);p.add_argument('--answer-file')
    p.add_argument('--availability',choices=['OK','TIMEOUT','UNAVAILABLE','NO_ANSWER'],default='OK');a=p.parse_args()
    if a.availability=='OK' and not a.answer_file:p.error('--answer-file required with OK')
    raw=Path(a.answer_file).read_bytes() if a.answer_file else None
    print(json.dumps(score(a.task,raw,a.availability),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
