l=["I ", " am", " doing", ' Python Programming']
f=open("datafile1","a")
f.write("Hello what are you doing ?\n")
f.write("I am doing fine.\n")
f.write("What about you?\n")
f.writelines(l)
f.close()