def trans(prices):
    if len(prices) < 2:
        return 0
    
    min_price = prices[0]  
    max_profit = 0         

    for i in range(1, len(prices)):
        
        if prices[i] < min_price:
            min_price = prices[i]  
        
        else:
            profit = prices[i] - min_price
            if profit > max_profit:
                max_profit = profit
    
    return max_profit

print(trans([7,1,5,3,6,4]))  
print(trans([7,6,4,3,1]))   
print(trans([1,2]))           
