score = int(input("Score: "))

if score < 0 or score > 100:
    print("Invalid Score")

if score < 60:
    print("Fail")
else:
    print("Pass")