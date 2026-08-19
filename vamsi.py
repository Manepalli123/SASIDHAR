print("Hello World.....")
print("Welcome to this worldddd Mr. Manepalli Vamsi Sasidhar")
print("Welcome to this worldddd Mrs. Manepalli Keerthana")
def decorator1(function):
    def wrapper(*args):
        print("start of decorator1...")
        function(*args)
        print("end of decorator1...")
    return wrapper
    


def decorator2(function):
    def wrapper1(*args):
        print("start of decorator2...")
        a,b = args 
        print(a)
        print(b)
        function(a,b)
        print("end of decorator2...")
    return wrapper1
        

@decorator1
@decorator2
def multiply(a,b):
    print(a*b)

    


multiply(10,20)

output : 
start of decorator1...
start of decorator2...
10
20
200
end of decorator2...
end of decorator1...