# Created and owned by Shoukhin.
"""Exact median absolute deviation audit for repeated speed tests."""
import argparse
from fractions import Fraction
import json

def uint(value,lo,hi):
    if type(value) is not int or not lo<=value<=hi:
        raise ValueError("invalid integer")
    return value

def med(values):
    values=sorted(values);n=len(values)
    if n%2:return Fraction(values[n//2])
    return (Fraction(values[n//2-1])+Fraction(values[n//2]))/2

def rational(value):
    if value is None:return None
    return {"numerator":value.numerator,"denominator":value.denominator}

def audit(data):
    if not isinstance(data,dict):raise ValueError("object required")
    values=data.get("samples_bps")
    if not isinstance(values,list) or len(values)>100000:
        raise ValueError("invalid readings")
    minimum=uint(data.get("minimum_samples",5),1,100000)
    limit=uint(data.get("max_mad_basis_points",500),0,1000000)
    samples=[uint(x,0,10**18) for x in values]
    n=len(samples);center=med(samples) if n else None
    mad=med([abs(x-center) for x in samples]) if n else None
    relative=mad*10000/center if center else None
    enough=n>=minimum
    passed=enough and relative is not None and relative<=limit
    return {"count":n,"minimum_samples":minimum,"minimum_bps":min(samples) if n else None,
            "maximum_bps":max(samples) if n else None,"median_bps":rational(center),
            "mad_bps":rational(mad),"relative_mad_basis_points":rational(relative),
            "max_mad_basis_points":limit,"sufficient_samples":enough,
            "zero_median":center==0 if center is not None else False,"passed":passed}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:data=json.load(f)
        r=audit(data);print(json.dumps(r,indent=2))
        return 0 if r["passed"] else 1
    except (OSError,ValueError):p.error("invalid speed observations")
if __name__=="__main__":raise SystemExit(main())
