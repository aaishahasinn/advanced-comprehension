numbers={1,2,3,4,5,6}
even=[x for x in numbers if x%2==0]
print("the list of even numbers from the original list", even)

myDict={str(x): x**2 for x in [1,2,3,4,5]}
print(myDict)

#adding two list using map and lambda
numbers1=[1,2,3]
numbers2=[4,5,6]
result=map(lambda x,y: x+y, numbers1,numbers2)
print(list(result))

#using map
nums=[1,2,3,4,5]
def sq(n):
    return n*n
square=list(map(sq, nums))
print("square of numbers in list")
print(square)

#zip elements of two lists
s1=[2,3,1]
s2=['b','a','c']
s3=list(zip(s1,s2))
print(s3,'/n')

list1=[10,20,30,40]
list2=[100,200,300,400]
for x, y in zip(list1,list2[::-1]):
    print(x,y)

#zip into dictionary
stocks=['reliance','infosys','tcs']
prices=[2173, 1198, 1422]

new_dict={stocks: prices for stocks, prices in zip(stocks, prices)}
print('\n{}'.format(new_dict))

for i in range(10):
    #if value of 1 becomes 5 then the program is forced to exit
    if i==5:
        #print exit message
        print("exit.")
        exit()
    print(i)

