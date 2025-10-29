def main():
    address = 'B - 6, Lodhi road, Delhi'
    list1 = [1, 2, 3]
    list2 = ['a', 1, 'z', 26, 'd', 4]
    tuple1 = ('a', 'e', 'i', 'o', 'u')
    tuple2 = ([2, 4, 6, 8], [3, 6, 9], [4, 8], 5)
    dict1 = {'apple': 'red', 'mango': 'yellow', 'orange': 'orange'}
    dict2 = {'X': ['eng', 'hindi', 'maths', 'science'] ,'XII': ['english', 'physics', 'chemistry', 'maths']}

    #list1[3] = 4#error
    print(list1 * 2)#[1, 2, 3, 1, 2, 3]
    # #print(min(list2))//error
    print(max(list1))#3
    print(list(address))#['B', ' ', '-', ' ', '6', ',', ' ', 'L', 'o', 'd', 'h', 'i', ' ', 'r', 'o', 'a', 'd', ',', ' ', 'D', 'e', 'l', 'h', 'i']
    list2.extend(['e', 5])
    print(list2)#['a', 1, 'z', 26, 'd', 4, 'e', 5]
    list2.append(['e', 5])
    print(list2)#['a', 1, 'z', 26, 'd', 4, ['e', 5]]
    names = ['rohan', 'mohan', 'gita']
    names.sort(key= len)
    print(names)#['gita', 'rohan', 'mohan']
    list3 = [(x * 2) for x in range(1, 11)]
    print(list3)#[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
    del list3[1:]#[2]
    print(list3)
    list4 = [x + y for x in range(1, 5) for y in range(1, 5)]
    print(list4)#[2, 3, 4, 5, 3, 4, 5, 6, 4, 5, 6, 7, 5, 6, 7, 8]
    #tuple2[3] = 6#error
    #tuple2.append(5)#error
    #t1 = tuple2 + (5)#error
    print('_'.join(tuple1))#a_e_i_o_u
    print(list(zip(['apple', 'orange'], ('red', 'orange'))))#[('apple', 'red'), ('orange', 'orange')]
    print(dict2['XII'])#['english', 'physics', 'chemistry', 'maths']
    print(list(zip([1,2],(3,4))))
    print(dict2['XII'].append('computer science'),dict2)#None {'X': ['eng', 'hindi', 'maths', 'science'], 'XII': ['english', 'physics', 'chemistry', 'maths', 'computer science']}
    print('red' in dict1)#False
    print(list(dict1.items()))#[('apple', 'red'), ('mango', 'yellow'), ('orange', 'orange')]
    print(list(dict2.keys()) )#['X', 'XII']
    print(dict2.get('XI', 'None'))#None
    dict1.update({'kiwi':'green'})
    print(dict1)#{'apple': 'red', 'mango': 'yellow', 'orange': 'orange', 'kiwi': 'green'}
if __name__=="__main__":
    main()
