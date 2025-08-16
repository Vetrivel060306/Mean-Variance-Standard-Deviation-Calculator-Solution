import numpy as np

def calculate(my_list):
    if len(my_list) != 9:
        raise ValueError("List must contain nine numbers.")
    else:
        matrix = np.array(my_list).reshape(3, 3)
        #return matrix
        sums1=matrix.sum(axis=0)
        sums2=matrix.sum(axis=1)
        sums3=matrix.sum()
        max1=matrix.max(axis=0)
        max2=matrix.max(axis=1)
        max3=matrix.max()
        min1=matrix.min(axis=0)
        min2=matrix.min(axis=1)
        min3=matrix.min()
        std1=matrix.std(axis=0)
        std2=matrix.std(axis=1)
        std3=matrix.std()
        mean1=matrix.mean(axis=0)
        mean2=matrix.mean(axis=1)
        mean3=matrix.mean()
        var1=matrix.var(axis=0)
        var2=matrix.var(axis=1)
        var3=matrix.var()
        list_var=[var1.tolist(), var2.tolist(), var3.tolist()]
        list_mean=[mean1.tolist(), mean2.tolist(), mean3.tolist()]
        list_min=[min1.tolist(), min2.tolist(), min3.tolist()]
        list_max=[max1.tolist(), max2.tolist(), max3.tolist()]
        list_sum=[sums1.tolist(), sums2.tolist(), sums3.tolist()]
        list_std=[std1.tolist(), std2.tolist(), std3.tolist()]
        dict_all = {
            'variance': list_var,
            'mean': list_mean,
            'standard deviation': list_std,
            'min': list_min,
            'max': list_max,
            'sum': list_sum
        }
        return dict_all
