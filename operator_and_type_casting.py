from loguru import logger

length_of_land = 100
breadth_of_land = 100
bricks_cost_per_piece = 10.5
labour_mistri1 = "Jagmohan"
labour_mistri2 = "Rampyare"
is_home = True

#calculate the total area of the land
# total_area_of_land = length_of_land*breadth_of_land
# perimeter_of_land = 2*(length_of_land+breadth_of_land)

# logger.info(f"Total area of the land = {total_area_of_land}")
# logger.info(f"Perimeter of the land = {perimeter_of_land}")

length_of_land = int(input("enter the length of your land:"))
breadth_of_land = int(input("enter the breadth of your land:"))

total_area_of_land = length_of_land*breadth_of_land
logger.info(f"Total area of the land = {total_area_of_land}")



