def pattern2(a):
    for i in range(0,a):
      for j in range(0,a):
          if j<=i:
             print("*",end=" ")
      print()
    for i in range(a-1):
      for j in range((a-1)-i):
          print("*",end=" ")
      print()
def main():
    a=int(input("Eneter any number:"))
    pattern2(a)
if __name__=="__main__":
    main()
"""  
* 
* * 
* * * 
* * * * 
* * * * * 
* * * * 
* * * 
* * 
* 
  """