from loguru import logger
import configparser #module

config = configparser.ConfigParser()

config.read(r"C:\Users\Diksha Vodnala\Desktop\Data Engineering\config_file.ini")

def total_no_of_bricks(length,breadth,height):
    no_of_bricks_in_length_side = length*(height*2)
    total_no_of_bricks_in_length_side = no_of_bricks_in_length_side*2

    no_of_bricks_in_breadth_side = breadth*(height*2)
    total_no_of_bricks_in_breadth_side = no_of_bricks_in_breadth_side*2

    total_no_of_bricks = total_no_of_bricks_in_length_side+total_no_of_bricks_in_breadth_side
    return total_no_of_bricks

def total_cost_for_bricks(config):
    brick_cost = float(config["raw_materials"]["brick_cost"])
    total_no_of_bricks1=total_no_of_bricks(15,15,10)
    final_cost = brick_cost*total_no_of_bricks1
    return final_cost

result = total_cost_for_bricks(config)

logger.info(f"Total bricks cost to make 1 room {result}")

def total_cost_of_bricks_for_4bhk(config):
    brick_cost = float(config["raw_materials"]["brick_cost"])
    total_no_of_bricks1=total_no_of_bricks(15,15,10)
    final_cost = brick_cost*total_no_of_bricks1*4-brick_cost*3*15*(10*2)
    return final_cost

total_cost_of_bricks_for_4bhk_room = total_cost_of_bricks_for_4bhk(config)
logger.info(f"Total cost of bricks for 4bhk room {total_cost_of_bricks_for_4bhk_room}")



#chatgpt code for 4bhk rooms
# from loguru import logger
# import configparser

# config = configparser.ConfigParser()
# config.read(r"C:\\Users\\Diksha Vodnala\\Desktop\\Data Engineering\\config_file.ini")

# def bricks_for_wall(length, height):
#     return length * height * 2  # two sides plastered

# def total_bricks_for_4_rooms_horizontal(length, breadth, height):
#     # Unique vertical (length-side) walls
#     vertical_walls = 5 * bricks_for_wall(length, height)

#     # Unique horizontal (breadth-side) walls
#     horizontal_walls = 8 * bricks_for_wall(breadth, height)

#     total_bricks = vertical_walls + horizontal_walls
#     return total_bricks

# def total_cost_for_bricks(config):
#     brick_cost = float(config["raw_materials"]["brick_cost"])
#     total_bricks = total_bricks_for_4_rooms_horizontal(15, 15, 10)
#     final_cost = brick_cost * total_bricks
#     return final_cost

# result = total_cost_for_bricks(config)
# logger.info(f"Total bricks cost for 4 rooms in a line: {result}")


#Assignment
#Q1 calculating books cost for each student
#reading values from book_cost.ini

student_details = {1:["Math","History"],2:["Biology","Chemistry","History"],3:["Science"]}

config1 = configparser.ConfigParser()

config1.read(r"C:\Users\Diksha Vodnala\Desktop\Data Engineering\book_cost.ini")

cost_per_student = {}

for student,subjects in student_details.items():
    cost = 0
    for subj in subjects:
        cost += int(config1["books_costs"][subj.lower()])
    cost_per_student.update({student:cost})

logger.info(f"Costs of books for each student:{cost_per_student}")

#cost of books for each student after discount is applied
cost_per_student_with_discount = {}

for student,subjects in student_details.items():
    cost = 0
    if len(subjects)<2:
        for subj in subjects:
            cost += int(config1["books_costs"][subj.lower()])
        cost_per_student_with_discount.update({student:cost})
    else:
        for subj in subjects:
            cost += int(config1["books_costs"][subj.lower()])-int(config1["books_costs"][subj.lower()])*0.1
        cost_per_student_with_discount.update({student:cost})

logger.info(f"Costs of books for each student after discount is applied:{cost_per_student_with_discount}")

