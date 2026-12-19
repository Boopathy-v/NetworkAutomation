from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def download(name):
    # print(name ,f"{"download started"}")
    time.sleep(name)
    return f"{name}","Completed"
    
    # time.sleep(1)
    # print(name ,f"{"download completed"}")


works =[1,2,5,3,1,1,1,1,1,1,1,1,1,1,1]

# start1 = time.time()

# for work in works:
#     download(work)

# stop1=time.time()

# print(stop1-start1)




# start2 = time.time()


with ThreadPoolExecutor(max_workers=4) as Exec:
    futures = [Exec.submit(download, work) for work in works]
    


    for future in as_completed(futures):
        print(future.result())

# stop2=time.time()

# print(stop2-start2)