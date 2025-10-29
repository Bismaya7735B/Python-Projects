def main():
    address = 'Plot - 6, Nayapalli, Bhubaneswar'
    print(len(address))
    print(address[17:-1])
    print(address[-len(address): len(address)])
    print(address[:2] + address[-11:])
    print(address.find('bhubaneswar'))
    print(address.swapcase())
    print(address.split(','))
    print(address.isalpha())
if __name__=="__main__":
    main()
