prices = [7,1,5,3,1,6,4]
profit =0
minimum=float('inf')
for i in prices:
    minimum=min(minimum,i)
    profit=max(profit,i-minimum)
print(profit)
