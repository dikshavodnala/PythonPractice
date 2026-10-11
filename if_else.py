from loguru import logger

length_of_land = 100
breadth_of_land = 100
bricks_cost_per_piece = 10.5
labour_mistri1 = "Jagmohan"
labour_mistri2 = "Rampyare"
is_home = True

length_of_land = int(input("enter the length of land:"))

if length_of_land<100:
    logger.info(f"Your length is not sufficient to build 4BHK")
    
    if length_of_land>80:
        logger.info("you can build 2BHK")
    else:
        logger.info("your land is not having enough space")
elif length_of_land>500:
    logger.info(f"you can build 2 buildings")
else:
    logger.info(f"share more details")
