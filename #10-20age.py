#10-20age

age = int(input("Give your age: "))

if age < 10:
    print("You are too young to attend class by", 10 - age, "years")
else:

    if age > 20:
        print("You are too old to attend class by", age - 20, "years")
    else:
        print("You can attend class")
