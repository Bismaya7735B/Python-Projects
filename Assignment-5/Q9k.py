#find maximum occurred characters in a string
def countFrequency(str):
   freq_list={}
   for i in str:
       if i in freq_list:
           freq_list[i]+=1
       else:
           freq_list[i]=1
   high=max(freq_list.values())
   for key,value in freq_list.items():
       if value==high:
          print(f"{key}:{value}")
   return freq_list
def main():
    s=input("Enter a string/sentence:")
    print(f"Occurrance of each character:{countFrequency(s)}")

if __name__=="__main__":
    main()