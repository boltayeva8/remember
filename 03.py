# # bir nechta qiymatni bir qatorda kiritish kodi
# a,b,c,d,e = map(int,input().split())
# # 5 7 8 12 14
# sonlar = [a,b,c,d,e]
# print(min(sonlar))
# #2
# # bir necha qiymatni listga joylash bir qatorda
# numbers = list(map(int,input().split()))
# print(min(numbers))



#  #11
# sonlar = list(range(1,51))

# for son in sonlar:
#     if son%2 == 0:
# print(son)

# #12
# numbers = [2,-4, 45, 56,543]
# for i in number:
#     if i<0:
#         print(i)
# # sum - yig'indini hisoblash


# #13
# b = list(range(1,40))
# print(sum(b))
# print(min(b))
# print(max(b))


# numbers = list(map(int,input("10 ta son: ").split()))
# for i in numbers:
#     if i>0:
#         print(i)


# #21 
# v = list(map(int,input().split()))
# if sum(v)>100:
#     print("katta")
# else:
#     print('kichik')
    
# #22
# a = [3,4,7,9,12] 
# yigindi = 0
# for i in numbers:
#     if i%2==0:
#     yigindi += i
# print(yigindi)



# #23
# list3 = [2,3,4,5,23,123,23,4,0]
# print(0 in list3)
# katta = max(list3)
# print(list3.index(katta))


list3.sort()
print(list3)
list3.append(124)
list3.insert(0,4)
list3.pop(4)


numbers = [3,4,5,45,12,90,78,67,43,7]
yigindi = 0
manfiy_sonlar = []
for son in numbers:
    if son<0:
        manfiy_sonlar.append(son)
print(manfiy_sonlar)


#27
son = list(map(int,input().split()))
musbats = 0
for i in son:
    if i>0:
        musbats=+1
if musbats == len (son):
    print('Hammasi musbat son')
else:
    print("manfiy sonlar ham bor")            
    
    
    
    