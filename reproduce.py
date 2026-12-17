# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == 'fa0d2548260c8d5dc4ce835a672f19ab9f79e035ae3237d38c606d05b43ef14e', 'input fingerprint')
data = json.loads(raw)
check(len(data['peaks_kms'])==4,'witnesses')
for galaxy,(peak,flat) in data['peaks_kms'].items():
    q=peak/flat
    print(galaxy,q)
    check(.5<q<2 and not 2**(-.5)<q<2**.5,'ratio')
for j in (0,1):
    n=sum(row[j]<row[2] for row in data['minus_slopes'])
    check(n==119 and len(data['minus_slopes'])==135,'slope count')
    print(data['slope_columns'][j],n)
print('PASS: selected summary calculations')
