# Summarise the ternary census from the recorded outputs (no recomputation of BWTs).
screen=[l.split() for l in open('screen-n10.out')]
flat={tuple(p[:3]) for p in screen if p[3].split(',')[6]==p[3].split(',')[-1]}
rob=[l.split() for l in open('robust.out')]
ok={tuple(p[:3]) for p in rob if p[5]=='OK'}
cov={tuple(l.split()) for l in open('criterionC-covered.txt') if l.strip()}
order={tuple(p[:3]):p[4] for p in (l.split() for l in open('order-test.out'))}
b=ok|cov
print('injective morphisms, total image length <= 6:',len(screen))
print('flat on Lyndon words n<=10 (max constant n=7..10):',len(flat))
print('flat after robust rescreen:',len(ok))
print('certified by criterion C (conjugation, rho closure, K<=6):',len(cov))
print('  of which flat:',len(cov&ok),' screened as growing:',len(cov-ok))
print('flat but not certified:',sorted(ok-cov))
print('bounded or bounded-looking:',len(b),' order test on these:',{s:sum(1 for m in b if order[m]==s) for s in '+-0'})
print('order-preserving/reversing outside that set:',sum(1 for m,s in order.items() if s in '+-' and m not in b))
