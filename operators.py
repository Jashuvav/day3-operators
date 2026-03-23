Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=77
b=6
print(a+b)
83
print(a-b)
71
print(a/b)
12.833333333333334
print(a//b)
12
print(a**b)
208422380089
print(a%b)
5
a=5
b=6
a+=b
a
11
a-=b
a
5
a*=b
a
30
a//=b
a
5
a/=b
a
0.8333333333333334
a**=b
a
0.3348979766803842
a=3
b=4
a+=7
a
10
a-=3
a//=7
a
1
a=6
b=8
a+=b
b
8
b-=a
b
-6
b+=7
b
1
b*=a
b
14
a=4
b=3
b+=a
b
7
b-=a
b
3
b*=a
b
12
b//=a
b
3
b%=a
b
3
b/=4
b
0.75
b+=1.25
b
2.0

#comprassion
a=8
b=6
<=b
SyntaxError: invalid syntax
a<=b
False
b<=a
True
b>=b
True
a>=b
True
a==b
False
a!=b
True


#logical
a=8
b=7
a>b and b<a
True
a>b and b>a
False
a<b and b<a
False
a>b and b>b
False
a!=b and b==a
False

a>b or b<a
True
a>b or b>a
True
a<b or b>a
False
a<b or b<a
True
 not true
 
SyntaxError: unexpected indent
not True
False
not False
True


#identify
a=7
if type(a) is int:
    print("true")

    
true
if type(a) is not int:
    print("false")

    
b=6.7
is type(a) is float:
    
SyntaxError: invalid syntax
if type(a) is float:
    print("float")

    
if type(b) is float:
    print("b")

    
b

#membership
a=3,4,5,,6,7,8
SyntaxError: invalid syntax
a=3,4,5,6,7,8
if 4 in a:
    print(a)

    
(3, 4, 5, 6, 7, 8)
if 9 not in a:
    print(9)

    
9
if 33 in a:
    print(a)

    
>>> 
>>> #bitwise
...     
>>> #00=0
...     
>>> #11=1
...     
>>> a=7
>>> b=5
>>> a&b
5
>>> a=3
>>> b=4
>>> a&b
0
>>> bin(a)
'0b11'
>>> bin(b)
'0b100'
>>> '0b100'
'0b100'
>>> bin(1101)
'0b10001001101'
>>> #or
>>> #00=0
>>> #01=1
>>> 
>>> ~(x+1)
Traceback (most recent call last):
  File "<pyshell#140>", line 1, in <module>
    ~(x+1)
NameError: name 'x' is not defined
>>> bin(4)
'0b100'
>>> bin(8)
'0b1000'
>>> #^
>>> #11=0
>>> #01=1
>>> #00=1
>>> 
>>> a=4
>>> a<<3
32
>>> a>>2
1
