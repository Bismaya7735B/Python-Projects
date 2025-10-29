class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def getAvg(self):
        s=sum(self.marks)
        return s/len(self.marks)

if __name__=="__main__":
    s1 = student("Badal", [90, 89, 95])
    print(f"Average Marks of {s1.name} is {s1.getAvg():.2f}")
