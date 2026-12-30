import re

def hexrepl(match):
    value = int(match.group())
    return hex(value)

p = re.compile(r"\d+")
m = p.sub(hexrepl, "i live in 52 street, 2726 avenue 231spot" )
print(m)
