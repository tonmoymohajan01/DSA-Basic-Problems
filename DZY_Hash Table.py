class hashtable:
    def __init__(self, p):
        self.size = p
        self.arr = [None for i in range(p)]

    def set(self,n):
        for i in range(n):
            x = int(input())
            count = i +1 

            h = x % self.size 

            if self.arr[h] is not None:
                print(count)
                return
            
            self.arr[h] = x 
        
        print(-1)

p,n = map(int,input().split())
t = hashtable(p)
t.set(n)

