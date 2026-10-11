from loguru import logger

labour_name = ["Mahesh","Ramesh","Mithilesh","Suresh"]

logger.info(f"first element = {labour_name[0]}")

# labour_name.append("Ram")
# labour_name.append("Rahul")

# labour_name.insert(0,"Ram")

new_labour = ["Ram","Mohan"]

labour_name.extend(new_labour)

logger.info(f"list={labour_name}")

labour_with_wages = [["Mahesh",500],["Ramesh",400]]

logger.info(f"Labour {labour_with_wages[0][0]} is charging total of {labour_with_wages[0][1]} per day")

print(labour_with_wages[0][1])

print(labour_name[1:3])

print(labour_name[::-1])

