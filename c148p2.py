input('build a bit mask one 1 at exactly that position press enter')
for k in range(4):
    mask = 1<<k
    print('bit', k,'mask', mask,'binary',bin(mask)[2:])
n = int(input('enter a number (try 42 or 13)'))
guess = input('is bit 3 of' + str(n)+ 'on? (y/n)')
input('check if the nth bit is set AND with the mask press enter')
result = (n>>3)&1
if result:
    print('', 'binary', bin(n)[2:], ' bit 3 is ON your guess', guess)
else:
     print('', 'binary', bin(n)[2:], ' bit 3 is OFF your guess', guess)