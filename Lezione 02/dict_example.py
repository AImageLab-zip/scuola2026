

if __name__ == "__main__":
    d = {"a": 1, "b": 2, "c": 3}

    # for i in range(len(d)):
    #     print(d[i])

    for key in d:
        #print(key, ":", d.get(key))
        print(key, ":", d[key]) 

    ##############################

    values = list(d.values())
    keys = list(d.keys())

    for i in range(len(keys)):
        print(keys[i], ":", values[i])

    ##############################

    for value, key in zip(d.values(), d.keys()):
        print(keys[i], ":", values[i])

    ##############################

    for key, value in d.items():
        print(key, ":", value) 


    [1, 1, 4, 5, 1, 5]
    {1: 3, 4: 1, 5: 2}    
