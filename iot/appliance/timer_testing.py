from time import *
# Start timer
start_time = [int(time())]
end_time = [int(time())]
elapsed_time = [0]

# Code to be timed
# ...
while elapsed_time[0] < 5:
    end_time[0] = int(time())
    elapsed_time[0] = end_time[0] - start_time[0]

print("Elapsed time: ", elapsed_time)