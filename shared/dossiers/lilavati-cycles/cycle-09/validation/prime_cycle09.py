"""Derived number-theory experiment, NOT a textual primality algorithm.

Combines odd/even operation schedule (LIL-130), remainders (LIL-18),
square differences (LIL-138) and mutual division (existing कुट्टक helper).
Base-2 screening can prove composite, never proves prime by itself.
A sieve and Python's pow are independent validation references only.
"""
import json
from time import perf_counter
from src.kuttaka import mutual_divisor


def remainder_power(a, exponent, modulus):
    """Derived adaptation of LIL-130: retain शेष after every operation."""
    if type(exponent) is not int or exponent<0 or modulus<2:
        raise ValueError('nonnegative exponent and modulus >= 2 required')
    ops=[]
    while exponent:
        if exponent%2: ops.append(1); exponent-=1
        else: ops.append(0); exponent//=2
    v=1; a%=modulus
    for op in reversed(ops): v=(v*a if op else v*v)%modulus
    return v


def screen_base_two(n):
    """Return (status, factor or None, ordinary Fermat pass).

    Even values handled directly. For odd n>2, n−1=2^s*d. A remainder
    x!=±1 with x²≡1 proves composite; gcd(x−1,n) gives a proper factor.
    An ordinary final remainder unequal to one proves composite by the
    standard prime remainder theorem (modern comparison layer).
    Status 'inconclusive' never asserts primality. This experiment is
    related to the modern strong probable-prime screen and is not new.
    """
    if n<2: raise ValueError('candidate >= 2 required')
    if n==2: return 'inconclusive',None,True
    if n%2==0: return 'composite',2,False
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    x=remainder_power(2,d,n); factor=None; strong=(x==1 or x==n-1)
    for j in range(s):
        y=x*x%n
        if y==1 and x not in (1,n-1):
            g=mutual_divisor(x-1,n)
            if 1<g<n: factor=g
        if j<s-1 and y==n-1: strong=True
        x=y
    return ('inconclusive' if strong and x==1 else 'composite'),factor,x==1


def exact_trial_factor(n):
    """Editorial exhaustive fallback: return proper divisor or None."""
    if n==2: return None
    if n%2==0: return 2
    k=3
    while k*k<=n:
        if n%k==0:return k
        k+=2
    return None


def benchmark(limit=1_000_000):
    from math import isqrt
    flags=bytearray(b'\1')*(limit+1);flags[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if flags[p]:flags[p*p::p]=b'\0'*((limit-p*p)//p+1)
    report=dict(limit=limit,integers=limit-1,primes=sum(flags),composites=limit-1-sum(flags),odd_fermat_false_passes=0,odd_strong_false_passes=0,odd_nontrivial_square_factors=0,odd_inconclusive=0,screen_false_composite=0,exact_mismatches=0,invalid_factor=0,odd_composite_screen_no_factor=0,strong_false_pass_examples=[])
    t=perf_counter()
    for n in range(2,limit+1):
        status,f,fp=screen_base_two(n)
        if f is not None and not (1<f<n and n%f==0):report['invalid_factor']+=1
        if n%2 and not flags[n]:
            if fp:report['odd_fermat_false_passes']+=1
            if status=='inconclusive':
                report['odd_strong_false_passes']+=1
                if len(report['strong_false_pass_examples'])<12:report['strong_false_pass_examples'].append(n)
            if f:report['odd_nontrivial_square_factors']+=1
            if status=='composite' and not f:report['odd_composite_screen_no_factor']+=1
        if n%2 and status=='inconclusive':report['odd_inconclusive']+=1
        if flags[n] and status=='composite':report['screen_false_composite']+=1
        # A screen survivor needs an exact test; rejected composites need
        # no factor for classification, but a factor is independently checked if emitted.
        answer=status=='inconclusive' and exact_trial_factor(n) is None
        if answer!=bool(flags[n]):report['exact_mismatches']+=1
    report['elapsed_seconds']=round(perf_counter()-t,3)
    return report

if __name__=='__main__':
    print(json.dumps(benchmark(),indent=2))
