my_dict={1:"number","name":"ram","colour":['blue','red','green'],"tuple":(4,5,6)}
print(type(my_dict["name"]))
print(type(my_dict["colour"]))
print(type(my_dict["tuple"]))

numbers=dict(x=5,y=6)
print(numbers)
number1=dict({'x':34,'y':12})
print(number1)
number2=dict([('x',23),('y',43)])
print(number2)

Myfamily={"child1":{"name":"raj","year":2303},
          "child2":{"name":"mohan","year":2004},
          "child3":{"name":"rohan","year":2013}}
print(Myfamily['child1']['year'])
Myfamily['child2']['name']='mike'
print(Myfamily)

thisdict={"brand":"ford","model":"mustang"}
thisdict['model']="syte"
print(thisdict)

keys_list=thisdict.keys()
values_list=thisdict.values()
print(keys_list)
print(values_list)
print(thisdict.items())
for x in thisdict:
    print(x,thisdict[x])

d={1:'one',2:'two'}
print(d.pop(1))
print(d.popitem())
print(d)

print(thisdict.get('brand',"not found"))

d={1:"one",2:"two"}
d1={3:"three"}
d.update(d1)
print(d)

squares={x: x*x for x in range(5)}
print(squares)

odd={x: x*x for x in range(5) if x%2==1}
print(odd)
