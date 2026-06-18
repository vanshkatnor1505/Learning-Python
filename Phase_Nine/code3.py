# Program to generate multiplication tables from 2 to 20 and write it to the different files.
# place these files in a folder.

# initailizing n = 2 because tables starts from 2
n = 2

# for loop to generate tables till 20
for i in range(19):

    # writing tables to their files
    with open(f"Phase_Nine/tables/Table_of_{i+2}.txt", "w") as f:
        f.write(f"Table of {n} \n")
        
        # for loop to print eaach table 
        for i in range(10):
                f.write(f"{n} * {i+1} = {(n)*(i+1)} \n")

    n = n+1