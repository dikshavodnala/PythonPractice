def appl(fx,value):
    return 6+fx(value)

double = lambda x:x*2
print(double(5))

avg = lambda x,y:(x+y)/2
print(avg(3,5))

print(appl(double,2))  #function calling another function