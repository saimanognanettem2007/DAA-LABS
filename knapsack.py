# #greedy approach
# def knapsack(weight,prices,w):
#     n=len(weight)
#     items=[]
#     for i in range(n):
#         ratio=prices[i]/weight[i]
#         items.append((ratio,weight[i],prices[i],i))
#     items.sort(key=lambda x:x[0],reverse=True)
#     total_profit=0
#     selected_items=[]
#     for ratio,wt,pr,idx in items:
#         if(wt<w):
#             selected_items.append(idx)
#             total_profit=pr
#             w=w-wt
#     print("total profit is ",total_profit)
#     print("selected items are: ",selected_items)


# weight=[10,30,25,60,90,140]
# prices=[60,30,100,250,180,520]
# w=100 #maximum carrying capacity of the bag
# knapsack(weight,prices,w)


#fractional knapsack
def knapsack(weight,prices,w):
    n=len(weight)
    items=[]
    for i in range(n):
        ratio=prices[i]/weight[i]
        items.append((ratio,weight[i],prices[i],i))
    items.sort(key=lambda x:x[0],reverse=True)
    total_profit=0
    selected_items=[]
    for ratio,wt,pr,idx in items:
        if(wt<w):
            selected_items.append((idx,1))
            total_profit=pr
            w=w-wt
        else:
            frac=w/wt
            total_profit+(pr*frac)
            selected_items.append((idx,frac))
            w=0
            break

    print("total profit is ",total_profit)
    print("selected items are: ",selected_items)


weight=[10,30,25,60,90,140]
prices=[60,30,100,250,180,520]
w=100 #maximum carrying capacity of the bag
knapsack(weight,prices,w)
