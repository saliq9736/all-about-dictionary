test_dic={"maths":2,"science":2,"chemistry":2,"urdu":2,"english":1}
print("The original dictionary is : " + str(test_dic))
k=2
res=0
for key in test_dic:
    if test_dic[key] == k:
        res=res+1
print("frequency of",k,"is",res)

        