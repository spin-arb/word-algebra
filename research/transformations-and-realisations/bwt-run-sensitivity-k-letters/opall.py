import sys
exec(open('shape.py').read().split('for line in')[0].replace('lyn(8)','lyn(6)'))
part,np_=int(sys.argv[2]),int(sys.argv[3])
for i,line in enumerate(open(sys.argv[1])):
    if i%np_!=part: continue
    p=line.split(); print(*p[:3],p[3],opres(p[:3]))
