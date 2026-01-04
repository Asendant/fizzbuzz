def fizzbuzz(num) -> str:
    if num % 3 == 0 and num % 5 == 0:
        return "fizzbuzz"
    elif num % 3 == 0:
        return "fizz"
    elif num % 5 == 0:
        return "buzz"
    else:
        return ""
    
for i in range (1, 100):
    print("i: " + fizzbuzz(i))