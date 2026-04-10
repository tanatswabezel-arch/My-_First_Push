words=''' Beautiful is better than ugly.
          Explicit is better than implicit.
          Simple is better than complex.
          Complex is better than complicated.

'''
for vowels in words:
    if vowels not in 'a,e,i,o,u' :
        print(vowels,end='')