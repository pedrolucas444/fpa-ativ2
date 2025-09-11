def maxmin_select(valores, left, right):
    if left == right: 
        return valores[left], valores[left]
    if right - left == 1: 
        if valores[left] < valores[right]:
            return valores[left], valores[right]
        else:
            return valores[right], valores[left]
    
    mid = (left + right) // 2 
    min1, max1 = maxmin_select(valores, left, mid) 
    min2, max2 = maxmin_select(valores, mid + 1, right)   
    return min(min1, min2), max(max1, max2)  

if __name__ == "__main__":
    valores = [15, 3, 27, 10, 42, 8, 19, 33]
    minimo, maximo = maxmin_select(valores, 0, len(valores) - 1)
    print(f"min: {minimo}, max: {maximo}")