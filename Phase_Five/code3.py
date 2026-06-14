# what will be length of folowing set 
# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20') # length of s after these operations?


s = set()
s.add(20)
s.add(20.0)
s.add('20')

# OUTPUT {20, '20'} 
# because set consider float and int as same element if equal.
print(s)

# OUTPUT 2 
print(len(s))