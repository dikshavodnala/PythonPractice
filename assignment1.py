# Define a variable of all the labours and print the name of each labour.
# Condition:-
#     Labour names are:- Mahesh, Mithilesh,Ramesh, Sumesh
#     labour variable should be something like this 1st_labour, 2nd_labour and so on.

labour_1 = "Mahesh"
labour_2 = "Mithilesh"
labour_3 = "Ramesh"
labour_4 = "Sumesh"

print(f"Labour names are {labour_1}, {labour_2}, {labour_3}, {labour_4}")

# Q2. Define a variable of all the labours daily wage and print the name and wage of each labour.
# Condition:-
#     Labour names are:- Mahesh, Mithilesh,Ramesh, Sumesh and wages are 500,400,400,300 respectively
#     labour variable should be something like this 1st_labour_name,1st_labour_wage, 2nd_labour_name,
#     2nd_labour_wage and so on.
#     You are bound to use string formatting

labour1_wages = 500
labour2_wages = 400
labour3_wages = 400
labour4_wages = 300

print(f"Labour_1 is {labour_1} and wages is {labour1_wages} \nLabour_2 is {labour_2} and wages is {labour2_wages} \nLabour_3 is {labour_3} and wages is {labour3_wages} \nLabour_4 is {labour_4} and wages is {labour4_wages}")


paragraph =f'""" Programming aasan hai. We are going to learn this in depth. While learning we have to make sure that\n we are implemeting all the logics by ourself. The aim here is to build our "4 BHK" house with the\nhelp of \'Python programming\'. We have total land is of \\100 ft * 100ft /, to colmplete the house\nwe have total 6 labours with \'different skill set like "\\\\ building wall or building roof \\\\".\n\tI have to print this paragraph as it is given here."""'
print(paragraph)


#  Get all varibales address from RAM and you find if something is similar?
print(f"{id(labour_1)},{id(labour_2)},{id(labour_3)},{id(labour_4)},{id(labour1_wages)},{id(labour2_wages)},{id(labour3_wages)},{id(labour4_wages)}")