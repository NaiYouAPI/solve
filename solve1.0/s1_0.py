def sout(a):
    print(a)
    return 0
def sin2(a):
    return input(a)
def sin():
    return input()
def andy(a,b):
    return a and b
def ory(a,b):
    return a or b
def noty(a):
    return not a
def ModuloEquals(a,b,c,d):
    return a%b==c%d
def compar(a,b,c):
    if c=='=':
        return a==b
    elif c=='<':
        return a<b
    elif c=='>':
        return a>b
def absy(a):
    return abs(a)
def sort(arr):
    if len(arr) <= 1: return arr
    res = arr[:]
    def _qsort(low, high):
        if low >= high: return
        if high - low < 10:
            for i in range(low + 1, high + 1):
                temp, j = res[i], i - 1
                while j >= low and res[j] > temp: res[j + 1] = res[j]; j -= 1
                res[j + 1] = temp
            return
        mid = (low + high) // 2
        if res[low] > res[mid]: res[low], res[mid] = res[mid], res[low]
        if res[low] > res[high]: res[low], res[high] = res[high], res[low]
        if res[mid] > res[high]: res[mid], res[high] = res[high], res[mid]
        res[mid], res[high-1] = res[high-1], res[mid]
        pivot, i, j = res[high-1], low, high - 1
        while True:
            i += 1
            while res[i] < pivot: i += 1
            j -= 1
            while res[j] > pivot: j -= 1
            if i >= j: break
            res[i], res[j] = res[j], res[i]
        res[i], res[high-1] = res[high-1], res[i]
        _qsort(low, i - 1)
        _qsort(i + 1, high)
    _qsort(0, len(res) - 1)
    return res
def sort2(arr):
    if len(arr) <= 1: return arr
    def _merge_sort(a):
        if len(a) <= 10:
            for i in range(1, len(a)):
                temp, j = a[i], i - 1
                while j >= 0 and a[j] > temp: a[j + 1] = a[j]; j -= 1
                a[j + 1] = temp
            return a
        mid = len(a) // 2
        left, right = _merge_sort(a[:mid]), _merge_sort(a[mid:])
        if left[-1] <= right[0]: return left + right
        res, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]: res.append(left[i]); i += 1
            else: res.append(right[j]); j += 1
        res.extend(left[i:])
        res.extend(right[j:])
        return res
    return _merge_sort(arr[:])