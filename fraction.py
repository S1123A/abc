def fraction(capacity,weights,values):
    n = len(values)
    item = []
    for i in range(n):
        ratio = values[i]/weights[i]
        item.append((ratio,values[i],weights[i]))
        
    item.sort(reverse = True)
    total = 0.0
    
    for ratio,value,weight in item:
        if capacity >= weight:
            capacity -= weight
            total += value
        else:
            total += ratio * capacity
            break
    return total

values = [100, 60, 120] 
weights = [20, 10, 30] 
capacity = 50

result = fraction(capacity,weights,values)
print("maximum = ",round(result,2))
    