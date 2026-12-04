import re

text = "Today is a great day and I am happy to be alive"
search = re.search("^Today.*alive$", text)
print(search)

print(re.findall(r"[aeiop]", text))