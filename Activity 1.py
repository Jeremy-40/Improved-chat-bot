print("Hello, I am AI bot! What is you name?")
name = input()

print(f"Nice to meet you, {name}")

print(f"How are you feeling {name}? (good / bad)")
mood = input()

if mood == "good":
    print(f"Good to hear that {name}!")

else:
    print(f"I hope things get better {name}.")


def Part2():

    print(f"How old are you {name}?")
    age = input()

    print (f"So you are {age} years old {name}? (yes / no)")
    answer = input()

    if answer == "yes":
        print(f"Nice to hear that {name}!")

    else:
        print(f"Really? Then tell me your age again {name}")
        Part2()

Part2()

print(f"It was nice chatting with you {name}!")
















