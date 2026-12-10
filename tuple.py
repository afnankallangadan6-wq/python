t1=(1,2,3)
t2=(1,2,3)
print(t1+t2)

t=(1,2,3,4,5)
print(t[::-1])

t=(10,20,30,40)
temp=list(t)
temp[2]=99
t=tuple(temp)
print(t)

t=tuple("hello")
print(t)

t=('apple','banan','cherry')
a,b,c=t
print(t)

t=(1,2,3,4,5)
first,*mid,last=t
print(*mid)

s={1,2,3}
s.re(10)
print(s)