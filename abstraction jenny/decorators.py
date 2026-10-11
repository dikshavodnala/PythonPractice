def greet(fx):
    def mfx(a,b):
        print("Good morning")
        fx(a,b)
        print("Thanks for using this function")
    return mfx

@greet  
def hello():
    print("hello world")

@greet
def add(a,b):
    print(a+b)

# hello()
add(1,2)

