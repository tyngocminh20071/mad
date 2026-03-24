def next(s):
    arr = list(s)
    i= len(arr) -1

    while i >= 0:
        if arr[i] =='a':
            arr[i] ='b'
            return ''.join(arr)
        elif arr[i] == 'b':
            arr[i] = 'c'
            return''.join(arr)
        elif arr[i] =='c':
            arr[i] ='d'
            return ''.join(arr)
        else:
            arr[i] ='a'
            i -=1

    return 'a' *(len(s)+1)


test = ['aaa','abcd','ddd']
for i in test:
    print(next(i))
    
