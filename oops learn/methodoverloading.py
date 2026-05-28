class Example:
    def method(self,a,b=None):
        if b is None:
            print(f"Single argument{a}")
        elif isinstance(a,int) and isinstance(b,int):
            print(f"print two integers:{a},{b}")
        elif isinstance(a,int) and isinstance(b,int):
            print(f"Two Strings:{a},{b}")
        else:
            print(f"mixed types:{a},{b}")
obj=Example()
obj.method(1)
obj.method(2,23)
obj.method("hello","world")
obj.method(1,"word")