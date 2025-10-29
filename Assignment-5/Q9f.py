#counting vowels and consonants in a senetence
def count2(str):
    c1,c2=0,0
    for i in str:
        if 65<= ord(i)<=90 or 97<= ord(i) <=122:
          if i in 'aeiouAEIOU':
             c1+=1
          else:
             c2+=1
    return [c1, c2]

def main():
   s=input("Enter a sentence:")
   v1,v2=(count2(s))
   print(f"No. of vowels ={v1} and consonants ={v2}")

if __name__=="__main__":
    main()
