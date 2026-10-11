# length_of_land = 100
# breadth_of_land = 100
# length_of_garden = 100
# breadth_of_garden = 20
# length_of_home = 80
# breadth_of_home = 60

# cost_per_ft=8

def grass_cost(length_of_land,breadth_of_land,length_of_garden,
breadth_of_garden,length_of_home,breadth_of_home,cost_per_ft):
    total_area = length_of_land*breadth_of_land
    required_area=total_area-(length_of_garden*breadth_of_garden)-(length_of_home*breadth_of_home)
    cost_for_grass = required_area*cost_per_ft
    return cost_for_grass

final_grass_cost = grass_cost(100,100,100,20,80,60,8)

print(final_grass_cost)

    