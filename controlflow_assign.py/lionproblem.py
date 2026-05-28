total,rabbit,deer,birds,squirrels=map(int,input().split(","))
sum=rabbit+deer+birds+squirrels
if(sum<total):
    print("Baby lion is mischievous")
elif(sum==total):
    print("Baby lion is well behaved")
else:
    print("Counted wrongly")