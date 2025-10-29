# from collections import OrderedDict
# def fun(S):
#     c=OrderedDict()
#     for i in s:
#         if i in c:
#             c[i]+=1
#         else:
#             c[i]=1
#     for key, value in c.items():
#         print((value, key))
# if __name__=="__main__":
#     s='1222311'
#     fun(s)
# def fun(S):
#     c = []
#     for i in S:
#         if c and c[-1][1] == i:
#             c[-1] = (c[-1][0] + 1, i)
#         else:
#             c.append((1, int(i) if i.isdigit() else i))
#             # c.append((1, (i)))
#     for item in c:
#         print(item)
def fun(S):
    c = []
    for i in S:
        # Convert character to integer if it's a digit
        value = int(i) if i.isdigit() else i
        if c and c[-1][1] == value:
            c[-1] = (c[-1][0] + 1, value)
        else:
            c.append((1, value))
    for item in c:
        print(item)


if __name__ == "__main__":
    s = '1222311'
    fun(s)
"""


Loop through each character in the string S:
Python

for i in S:
AI-generated code. Review and use carefully. More info on FAQ.
This loop iterates over each character in the string S.
Check if the list c is not empty and the last element’s character matches the current character i:
Python

if c and c[-1][1] == i:
AI-generated code. Review and use carefully. More info on FAQ.
c is a list that stores tuples. Each tuple contains a count and a character.
c[-1] accesses the last element in the list c.
c[-1][1] gets the character part of the last tuple in the list.
This condition checks if the list c is not empty and if the character in the last tuple matches the current character i.
If the condition is true, update the last tuple by incrementing the count:
Python

c[-1] = (c[-1][0] + 1, i)
AI-generated code. Review and use carefully. More info on FAQ.
c[-1][0] gets the count part of the last tuple.
c[-1][0] + 1 increments the count by 1.
c[-1] = (c[-1][0] + 1, i) updates the last tuple with the new count and the same character.
If the condition is false, append a new tuple with count 1 and the current character i:
Python

else:
    c.append((1, i))
AI-generated code. Review and use carefully. More info on FAQ.
This line adds a new tuple (1, i) to the list c, indicating that the character i has been encountered for the first time.
Example Walkthrough:
Let’s walk through an example with the string S = '1222311':

First iteration (i = '1'):
c is empty, so the condition if c and c[-1][1] == i is false.
Append (1, '1') to c.
c becomes [(1, '1')].
Second iteration (i = '2'):
c is not empty, but c[-1][1] is '1', which is not equal to '2'.
Append (1, '2') to c.
c becomes [(1, '1'), (1, '2')].
Third iteration (i = '2'):
c is not empty, and c[-1][1] is '2', which is equal to '2'.
Update the last tuple to (2, '2').
c becomes [(1, '1'), (2, '2')].
Fourth iteration (i = '2'):
c is not empty, and c[-1][1] is '2', which is equal to '2'.
Update the last tuple to (3, '2').
c becomes [(1, '1'), (3, '2')].
Fifth iteration (i = '3'):
c is not empty, but c[-1][1] is '2', which is not equal to '3'.
Append (1, '3') to c.
c becomes [(1, '1'), (3, '2'), (1, '3')].
Sixth iteration (i = '1'):
c is not empty, but c[-1][1] is '3', which is not equal to '1'.
Append (1, '1') to c.
c becomes [(1, '1'), (3, '2'), (1, '3'), (1, '1')].
Seventh iteration (i = '1'):
c is not empty, and c[-1][1] is '1', which is equal to '1'.
Update the last tuple to (2, '1').
c becomes [(1, '1'), (3, '2'), (1, '3'), (2, '1')].
This results in the desired output:

(1, '1')
(3, '2')
(1, '3')
(2, '1')


"""