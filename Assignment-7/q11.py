def main():
    f = open("PYTHON", "w")
    f.write('" I am great" and')
    f.write(' " failure is a part of success"')
    f = open("PYTHON", "r")
    print(f.read())
    f.close()
if __name__=="__main__":
    main()