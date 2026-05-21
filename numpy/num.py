import numpy as np

#creation numpy
print(np.array([0,1,2,3]))
print(np.zeros([2,5]))
print(np.ones([3,5]))
print(np.arange(0,5)) # sequence of number from 0 to 5
print(np.linspace(0,9,10)) #equal division from 0 to 9 in float in 10 numbers
print(np.eye(3,4,2)) #give the diagonal with os amd 1s and start from 2 index .
print(np.random.randint(2,4)) #to generate the random int number
print(np.random.rand(3,6)) #to generate the random flaot number in row * column

#numpy properties 
np1 = np.eye(3,4)
print(np1)
print(np1.shape) #define the row * column of numpy . 
print(np1.ndim) #check wheather array is 1D or 1D or 3D and let us know . 
print(np1.size) #totall number of element . 
print(np1.dtype) #define the type of element in the array . 
print(np1.reshape(4,3)) #convert into row*column shape
print(np1.flatten()) #convert into single array  and You need a safe copy and You don’t want original array to change
print(np1.ravel()) #changed the original array ✅ and #convert into single array 
print(np1.T) #transpose of matrix (C*R)
print(np.arange(12).reshape(2,2,3))
#numpy Indexing and Slicing
# ID indexing
indexing_array = np.arange(0,10)
print(indexing_array[4])

#2D Indexing
sec_indx = np.random.randint(1,40,(3,6))
print(sec_indx)
print(sec_indx[::-1])
print(sec_indx[2][3])

# 3D indexing

thir_indx = np.random.randint(1,30,(3,4))
print("================3d araay===========")
print(thir_indx,"=======input")
print(thir_indx[0:,2],'===ouptut')
print(thir_indx[0:,2][thir_indx[0:,2]%2==0])

#Array Operation 
a = np.arange(12).reshape(3,4)
print(a,"===========a=======")
b= np.arange(12).reshape(3,4)
print(b,"==========b=======")
print(a+b) #adding
print(a*b)
print(a-b)
print(a**b)

#Mathematical function 
print(np.sqrt(a))
print(np.exp(a))
print(np.log(a))
print(np.sin(a))
print(np.cos(a))

#Aggregation Operation
print(np.sum(a,axis=0))
print(np.mean(a))
print(np.max(a,axis=0))
print(np.min(a))
print(np.std(a))
print(np.var(a))

#Matrix Operator
c = [1, 2]          # shape (2,)
d = [[3, 4],
     [5, 6]]        # shape (2,2)

print(np.dot(c,d)) # c@d
print(np.linalg.det(d))
print(np.linalg.inv(d))
print(np.linalg.eigh(d))

#Stack and splitting Arrays 
# 1.
e=[[1,2,3],[7,8,9]]
f=[[4,5,6],[10,11,12]]
print(np.vstack((e,f))) #Adds arrays one below another , Vertical Stack (row-wise)
print(np.hstack((e,f))) #Add array on below another , horizontal stack (col-wise)
print(np.dstack((e,f))) #stack along depth (axis = 2) and It converts 2D arrays into a 3D array 
print(np.concatenate((e,f)))
print(np.concatenate((e,f),axis=1))
 
#Splitting --> divide array into multiple parts
arr = np.array([1, 2, 3, 4])

print(np.split(arr, 2))
print(np.hsplit(arr,2)) #horizontal split

arr2 = np.array([
    [1, 2],
    [3, 4]
])
print(np.vsplit(arr2,2)) #vertical split
# Unequal split → np.array_split()
print(np.array_split(arr,3))


#Iteration techniques 
#iteration in 2d array ----------------------------------iteration-------------------------
arr = np.array([[1, 2],
                [3, 4]])
for row in arr:
    print(row)
    
#flat for - Iterates element by element (any dimension)
for x in arr.flat:
    print(x)
    
# nditer() - Efficient multi-dimensional iterator.
for x in np.nditer(arr,order='F'): #order means column wise
    print(x)

#and use op_flags=['readwrite'] when modify value whilee iteration
for x in np.nditer(arr,op_flags=['readwrite']): 
    x[...] = x**2
print(arr) 

#iteration with index
for index,x in np.ndenumerate(arr):
    print(index,x)

#iteration with multiple arr
for x,y in np.nditer([a,b]):
    print(x,y)
    

#====================searching=========================
print("====================searching=================")
print("=============where=========")
array = np.array([0,1,2,3,4])
print(np.where(array>2))
print(np.where(array%2 == 0))
print(np.where(array%2 ==0,0,array))
print("-----------------searchsorted--------------")
#Finds index where element should be inserted (sorted array required) and you can also pass the left and right parameter . 
arr1 = np.array([1,2,3,4,5,6,7])
print(np.searchsorted(arr1,9))
print(np.searchsorted(arr1,9,side='right'))

#find the non-zeros indices 
arr3 = np.array([0,1,2,3,0,4,0])
print(np.nonzero(arr3))
arr4 = [[0,2],[3,0]]
print(np.argwhere(arr4)) #co-ordinate of non-zero
print(np.extract(arr3 > 2,arr3)) #extract based on condition

#boolean masking
mask = arr3 > 2
print(arr3[mask])

#========================================sorting==========================
print(np.sort(arr3))
array_check = np.array([[1,4],[3,2]])
print(np.sort(array_check,axis=1)) #sort along axis 

print(np.argsort(arr3)) #return the indices sorted order . 

#multikey sorting 
a = np.array([1,1,2,2])
b = np.array([3,2,1,4])
print(np.lexsort((b,a))) # ye sorting krta hai multiple columns par aur sort krne ke liye indices deta hai . 

#complex number sorting
arr = np.array([3+2j, 1+5j, 2+1j])
print(np.sort_complex(arr))

#indices of partition
arr = np.array([7, 2, 5, 3, 19,6, 9])
print(np.argpartition(arr, 1)) #return the indices to srot the array  and ye full sort nahi and k the element ko correct jagh par rkhta hai . 

arr = np.array([1, 2, 2, 3, 1])

print(np.unique(arr))  #unique + sorted
print(np.unique(arr, return_counts=True))
print(np.unique(arr, return_index=True))

#========================advance search + srt combination================
# Top-K elements
arr = np.array([10,20,50,30,40])
k = 2
print(np.partition(arr,2)[-2:])

#3.2 Sorting based on another array
values = np.array([100, 200, 300])
keys = np.array([2, 1, 3])

sorted_indices = np.argsort(keys)
print(values[sorted_indices])

#Rank of element
arr = np.array([40,10,30])
rank = np.argsort(np.argsort(arr))
print(rank)

#find dupliCates
arr = np.array([1,2,3,2,3,2,35])
vals,count = np.unique(arr,return_counts = True)
print(vals[count > 1])

#all and any 
print(np.all(arr >=1))
print(np.any(arr>=35))

#====================file handling======================
import numpy as np

arr = np.array([10, 20, 30])

np.save('data.npy', arr)

loaded = np.load('data.npy')
np.load('data.npy', allow_pickle=True) # needed for object array 
print(loaded)

a = np.array([1, 2])
b = np.array([3, 4])

np.savez('data.npz', arr1=a, arr2=b) #save multiple array 

data = np.load('data.npz')

print(data['arr1'])
print(data['arr2'])

np.savez_compressed('data_compressed.npz', a=a, b=b) #compressed

arr = np.array([10, 20, 30])

np.savetxt('data.txt', arr) #save as text 
np.savetxt('data.txt', arr, fmt='%d', delimiter=',') #with formatting
data = np.loadtxt('data.txt')
print(data)


#Advanced 
data = np.genfromtxt('data.txt', delimiter=',', filling_values=0) #useful when missing data nad mixed data format .

#save csv 
arr = np.array([[1, 2], [3, 4]])

np.savetxt('data.csv', arr, delimiter=',', fmt='%d')

#load csv 
data = np.loadtxt('data.csv', delimiter=',')