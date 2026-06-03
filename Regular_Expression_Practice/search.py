import re
text="Alan Turing was a pioneer of theoretical computer science and artificial intelligence.He was born on 23 June 1912 in Maida Vale,London"

res=re.search("a",text)
print("Result={}".format(res))