l=[20,30,40,50]
del l[1]
print(l)


h=[20,30,40,50]
h.pop(2)
print(h)


l=[20,30,40,50,60]
l.remove(60)
print(l)

s=[20,30,40,50,60]
s.clear()
print(s)

l=[20,30,40,50]
l[0]=10
print(l)


p=[12,20,30,40,50]
p.insert(0,10)
print(p)


c=[20,40,50,60]
c.append(70)
print(c)

c=[20,40,50,60]
n=[50,60]
c.append(n)
print(c)



l=[20,30,40,50,60]
n=[50,60]
l.extend(n)
print(l)

