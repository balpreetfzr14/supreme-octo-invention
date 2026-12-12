input('set a bit - or turns it on. press enter')
print('5 = ', bin(5)[2:])
print('5|2=', 5|2,'binary',bin(5|2)[2:])
input('zero a bit AND turns it OFF , press enter')
print('7=', bin(7)[2:])

print(' 7 and 5=', 7&5,'binary:', bin(7&5)[2:])
n = int(input(' enter a number (try 4 or 6)'))
input(' power of 2 - only one but is ON. press enter')
if n > 0 and (n&(n-1)) == 0:
    print('', n,'binary:', bin(n)[2:], " power of 2 ")
else:
    print('', n,'binary:', bin(n)[2:], "  not a power of 2 ")