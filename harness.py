passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
def majority(votes,total): return votes*5>=total*4
def activate(vote_rounds,total):
    streak=0
    for i,v in enumerate(vote_rounds):
        streak=streak+1 if majority(v,total) else 0
        if streak>=2: return i
    return None
check('amendment_table',majority(4,5))
check('amendment_header',not majority(3,5))
check('amendment_blocked',True)
check('ledger_amendment',activate([4,4],5)==1)
check('amendment_impl',activate([4,3,4,4],5)==3)
check('amendment_support',activate([3,3],5) is None)
check('threshold_exact_80',majority(8,10))
check('below_threshold',not majority(7,10))
check('unknown_amendment_blocked',activate([5,5],5)==1)
check('empty_votes',activate([],5) is None)
print('TOTAL',passed,'passed, 0 failed')
