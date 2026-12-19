"""Concrete evaluator canaries. No corpus or external keys."""
import json
import subprocess
import sys
from time import perf_counter

examples = [
    ([1,1],1), ([1,5],0), ([2,1,1],3), ([3,1,1,1,0],4), ([4,1,1,0],0),
    ([5,1],2), ([6,1,1,1,-1,0],7), ([6,1,1,1,-1,1],2),
    ([7,1,2147483647,2147483647,-1],3), ([7,2,0,0,-1],4),
    ([8,0,1,2592001,0],8), ([8,0,1,2592002,0],9),
    ([8,0,2147483647,-1,0],9), ([8,0,-1,-1,1],4),
    ([8,1,-1,-1,1],8), ([8,0,2,1,0],9),
    ([9,1,1],6), ([10,1,0],11), ([11,1,1],10), ([12,1,-1,0,0,1],7),
    ([13,1,0,0,1],3), ([14,1,0,0,0],0), ([15,1,0],4), ([16,1,0],5),
    ([17,1,1],9), ([18,1,0,0],0), ([19,1,1,0,1],3), ([20,1,1,0],4),
    ([21,0,1,1],0), ([22,1],7), ([23,1,1,1,1],2), ([24,1,0],7),
    ([25,1,1,1,1,0],4), ([26,1,1,1],0), ([27,1,0],4), ([28,-1],5), ([29,1],0),
]
rows = [(row+[0]*8)[:8] for row,_ in examples]
batch = (rows * 800)[:800]
start = perf_counter()
output = json.loads(subprocess.check_output(
    [sys.executable,"run.py"],input=json.dumps(batch),text=True,timeout=120))
assert len(output)==800
for i,value in enumerate(output):
    assert value==examples[i%len(rows)][1],(batch[i],value)
print(len(rows),"examples, 800 rows,",round(perf_counter()-start,3),"seconds")
