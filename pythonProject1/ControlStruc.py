def main():
    # total = 0
    # count = 20
    # while count > 5:
    #     total += count
    #     count -= 1
    # print(total)#195

    # total = 0
    # N = 5
    # for i in range(1, N + 1):
    #     for j in range(1, i + 1):
    #         total += 1
    # print(total)#15

    # total = 0
    # N = 10
    # for i in range(1, N + 1):
    #     for j in range(1, N + 1):
    #         total += 1
    # print(total)#100

    # total = 0
    # N = 5
    # for i in range(1, N + 1):
    #     for j in range(1, i + 1):
    #         total += 1
    #         total -= 1
    # print(total)#0

    # total = 0
    # N = 5
    # for i in range(1, N + 1):
    #     for j in range(1, N + 1):
    #         total += i
    # print(total)#75
    # total = 0
    # N = 5
    # for i in range(1, N + 1):
    #     for j in range(1, i + 1):
    #         total += j
    # print(total)#35
    # total = 0
    # N = 5
    # for i in range(1, N + 1):
    #     for j in range(1, N + 1):
    #         total += i + j
    # print(total)#150

    total = 0
    N = 5
    for i in range(1, N + 1):
        for j in range(1, i + 1):
            for k in range(1, j + 1):
                total += 1
    print(total)


if __name__=="__main__":
    main()