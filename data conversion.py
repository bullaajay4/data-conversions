Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#data conversions
#int
int(9)
9
int(9.7)
9
int("hi")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("hi")
ValueError: invalid literal for int() with base 10: 'hi'
int(6+9j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(6+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(Flase)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    int(Flase)
NameError: name 'Flase' is not defined. Did you mean: 'False'?
int(false)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    int(false)
NameError: name 'false' is not defined. Did you mean: 'False'?
int(False)
0
#Float
float(4)
4.0
float(9.6)
9.6
float("hi")
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    float("hi")
ValueError: could not convert string to float: 'hi'
float(9+5j)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    float(9+5j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> #Srt
>>> str(4)
'4'
>>> str(9.8)
'9.8'
>>> str("hi")
'hi'
>>> str(9+5j)
'(9+5j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> #complex
>>> complex(2)
(2+0j)
>>> complex(9.7)
(9.7+0j)
>>> complex("hi")
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    complex("hi")
ValueError: complex() arg is a malformed string
>>> complex(0j)
0j
>>> complex(2+6j)
(2+6j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> #bool
>>> bool(3)
True
>>> bool(9.9)
True
>>> bool("hi")
True
>>> bool(6+8j)
True
>>> bool(True)
True
>>> bool(False)
False
