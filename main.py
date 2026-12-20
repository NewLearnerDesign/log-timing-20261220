import re,sys
t=sum(map(float,re.findall(r'took=([\d.]+)ms',sys.stdin.read())))
print(int(t)if t==int(t)else t)
