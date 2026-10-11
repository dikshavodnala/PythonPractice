import time
import random
from concurrent.futures import ThreadPoolExecutor

tables= ["orders","products","customers","reviews","cancels"]


def my_func(p_x):
        
    wait = random.randint(1,10)
    time.sleep(wait)
    print(f"I am {p_x}. I took {wait} seconds")

# my_func(101)

#without multithreading, processing each table one after the other
# for i in tables:
#     my_func(i)

#using multithreading
with ThreadPoolExecutor(max_workers=len(tables)) as executor:
    #map method
    # futures=executor.map(my_func,tables)

    #this for loop executes tables concurrently
    for i in tables:
        #submit method
        future = executor.submit(my_func,i)
