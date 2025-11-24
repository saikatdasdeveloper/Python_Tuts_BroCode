data = [2, 3, 1, 2, 4, 3]
sub_arr = []
def find_sub_arr(target : int):

    result = 0
    if data[0] == target:
        print('Index at 0')
        return
    else:
        while not result >= target:
            for i in range(len(data)-1):
                result = result+data[i]
                sub_arr.append(data[i])
                print(result)
                if result >= target:
                    print('Got It')
                    print(sub_arr)
                    return






find_sub_arr(7)

