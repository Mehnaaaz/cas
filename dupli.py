def common_ele(list1,list2):
    common=[]
    for i in list1:
        if i in list2 and i not in common:
            common.append(i)
    return common

common_ele([1,2,3,4],[3,4,5,6])