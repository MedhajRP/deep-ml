def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    ans = sum(x for x in values)/len(values)
    return ans
