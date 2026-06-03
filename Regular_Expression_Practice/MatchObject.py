import re
text="Alan aTuringb was a pioneer of theoretical computer science and artificial intelligence.He was born on 23 June 1912 in Maida Vale,London"
res1=re.search("computer",text)
print("Match Object={}".res1.group())
print("Start method Output=",res1.start())
print("End method Output=",res1.end())
print("Span method Output=",res1.span())
print("Match Object for re={}".res1.group())
text2=r'search \\ in this string'
res1=re.search("computer",text)
