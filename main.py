import time
def myFunction(n):
    iteration1 = 0
    iteration2 = 0
    iteration3 = 0
    start1 = time.time()
    for i in range(0, n+1):
        print("first loop")
        iteration1 +=1
    end1 = time.time()
    start2 = time.time()
    j=1
    while j<n+1:
        print("second loop", j)
        j = j*2
        iteration2 +=1
    end2 = time.time()
    start3 = time.time()
    for i in range(0,100):
        print("third loop")
        iteration3+=1
    end3 = time.time()
    print(f"n is {n}")
    print(f"1st for loop took {end1-start1} seconds and took {iteration1} iterations")
    print(f"while loop took {end2-start2} seconds and took {iteration2} iterations")
    print(f"2nd for loop took {end3-start3} seconds and took {iteration3} iterations")
myFunction(500)

print("first for loop is O(n)")
print("while loop is O(log n)")
print("second for loop is O(1)")