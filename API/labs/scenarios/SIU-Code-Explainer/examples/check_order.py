arrivals = ["Zoe", "Ana", "Zoe", "Bo"]

order = list(dict.fromkeys(arrivals))

for name in order:
    print(name)

assert order == ["Zoe", "Ana", "Bo"]
