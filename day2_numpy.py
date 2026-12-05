import numpy as np
# a=np.array([10,20,30,40])
# print(a)
# import numpy as np
# a=np.array([5,10,15,20])
# print(a.ndim)
# b=np.array([[1,2,3],
#            [4,5,6]])
# print(b.shape)
# print(b.size)
# print(b.dtype)
# a=np.zeros(5)
# print(a)
# a=np.ones(5)
# print(a)
# b=np.ones((2,3))
# print(b)

# np.arrange(start,stop,step) stop include nhi hota ,start hota h
# a=np.arange(5,35,5)
# print(a)

# np.linspace(start,stop,numbers)equally spaced number generate krta h in the given range here stop is included
# a=np.linspace(0,20,5)
# print(a)
# a=np.array([5,10,15,20,25])
# print(a[2])
# print(a[-1],a[-2])
# print(a[0:3]) here slicing concept start is included while end is excluded
# a=np.array([[10,20,30],
#            [40,50,60]])
# print(a[0,1])
# print(a[0,:])
# print(a[:,2])


# a=np.array([12,24,36,48,60])
# print(a+10)
# print(a*2)
# print(np.sum(a))
# print(np.mean(a))
# print(np.median(a))
# print(np.std(a))


# a=np.array([1,2,3,4,5,6])
# b=a.reshape(3,2)
# print(b)
# c=np.array([[1,2,3],[4,5,6]])
# d=c.flatten()
# print(d)
# print(c.T)
# print(np.split(a,2))


# a=np.random.randint(1,50,10)
# print(a)
# b=np.array([45,12,67,23,89,10])
# print(np.sort(b))
# c=np.array([11,22,33,44,55,66])
# print((c[c%2==0]))
# print(c[c>30])
# print(np.where(c>50,"pass","fail"))
marks=np.random.randint(1,100,10)
print("average marks", np.mean(marks))
print("highest marks", np.max(marks))
print("lowest marks", np.min(marks))
below40=marks[marks<40]
print("less than 40",len(below40))
above75=marks[marks>75]
print("above than 75", len(above75))
print(np.sort(marks))
