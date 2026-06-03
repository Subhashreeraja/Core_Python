import re
text="Alan aTuringb was a pioneer of theoretical computer science and artificial intelligence.He was born on 23 June 1912 in Maida Vale,London"
res1=re.findall("Turing",text)
res2=re.findall("Turing",text)
print("Result={}".format(res1))
print("Result={}".format(res2))