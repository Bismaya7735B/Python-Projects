#counting ocurances of each chracter in a string
def countfreq(str):
    freq={}
    for i in str:
        if i!=" ":
          if i in freq:
             freq[i]+=1
          else:
             freq[i]=1
    return freq

def main():
    s=input("Enter a sentence:")
    print("Occurance of each character:\n")
    print(countfreq(s))

if __name__=="__main__":
    main()