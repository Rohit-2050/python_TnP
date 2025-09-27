#1
n = int(input())
count = 0
while(n>0):
    ld = n % 10
    
    n = n // 10
    count+=1
    
print(count)  

#2
a,b = map(int,input().split())
count = 0
for i in str(a):
    if i == str(b):
        count+=1
        
print(count)
