import functools

def hello():
    print("Hello")

def decorator_foo(funz):
    @functools.wraps(funz)
    def wrapper(*args, **kwargs):
        print("Before")
        funz(*args, **kwargs)
        print("After")
    return wrapper

@decorator_foo
def hello_name(name=""):
    print("Hello", name)

print(hello)
print(hello_name)

hello_name()
hello_name("Federico")

# decorated_foo2 = decorator_foo(hello_name)
# decorated_foo2("Federico")
#hello_name = decorated_foo2



# decorated_foo = decorator_foo(hello)
# decorated_foo()


