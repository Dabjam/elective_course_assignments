class RecentCounter:
    def __init__(self):
        self.times = []  
    
    def ping(self, t):
        
        self.times.append(t)
        
        while len(self.times) > 0 and self.times[0] < t - 3000:
            self.times.pop(0)
        
        return len(self.times)

counter = RecentCounter()

print(counter.ping(1))    
print(counter.ping(100))  
print(counter.ping(3001)) 
print(counter.ping(3002)) 