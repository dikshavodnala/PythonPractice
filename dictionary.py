from loguru import logger

labour_with_cost = {"Mahesh":500,"Suresh":730}

labour_with_cost["Sanjay"]=600

logger.info(labour_with_cost.keys())
logger.info(labour_with_cost.values())
logger.info(labour_with_cost.items())

logger.info(labour_with_cost)

for key in labour_with_cost:
    print(key)

#print key-value pairs
for name in labour_with_cost:
    logger.info(f"{name},{labour_with_cost[name]}")

for key,value in labour_with_cost.items():
    logger.info(f"{key},{value}")



#Assignment
labour_with_cost = {"Mahesh":500,"Ramesh":400,"Mithilesh":400,"Suresh":300,"Jagmohan":1000,"Rampyare":800}

#find the total labour cost if total working days was 50, Mahesh was absent for 3 days and Jagmohan was absent for 7 days

total_labour_cost = 0

for key,value in labour_with_cost.items():
    if key=="Mahesh":
        total_labour_cost +=value*47
    elif key=="Jagmohan":
        total_labour_cost+=value*43
    else:
        total_labour_cost+=value*50

logger.info(total_labour_cost)


#method 2
total_labour_cost=0
labour_absent = {"Mahesh":3,"Jagmohan":7}

for name in labour_with_cost:
    if name in labour_absent:
        total_labour_cost+= labour_with_cost[name]*(50-labour_absent[name])
    else:
        total_labour_cost+=50*labour_with_cost[name]
print(total_labour_cost)

