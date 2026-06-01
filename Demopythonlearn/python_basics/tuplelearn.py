mytuple=12,
print(type(mytuple))
mytuple2=24,12,[3,4,5]
print(type(mytuple2))
mytuple3=(53)
print(type(mytuple2))
print(type(mytuple2[2]))
print(id(mytuple2))
mytuple2 = (100,) + mytuple2[1:]
print(id(mytuple2))

addr="monty@python.org"
uname,domain=addr.split("@")
print(type(addr))
print(type(uname))
print(type(domain))

quo,rem=divmod(12,5)
print(quo)
print(rem)
