from loguru import logger

def final_cart_amount(*args,discount=0.5):
    try:
        result = 0
        for amount in args:
            result+=amount
        print(result)

        amount_after_discount = result - result*discount

        return amount_after_discount
    except NameError:
        logger.info("Variable is not found")
        raise Exception("please check the variable name")
    except TypeError:
        logger.info("Please provide the amount in integer")
        raise Exception("Value provided is not an integer coming from TypeError")
    except Exception as e:
        logger.info("cannot process the cart amount")
        # raise e

try:
    amount_to_be_paid = final_cart_amount(100,500,100,300,500)
    # amount_to_be_paid = final_cart_amount(100,500,100,300,"500")  #this will give error bcoz 500 is a string
    logger.info(amount_to_be_paid)
except Exception as e:  #raised exception from line 16 will be catched here and print line 16 print statement
    logger.info(e)
    raise e

logger.info("done")


# Q Assignment
#Write a program to open a file. If file is empty then raise an exception.
#If its not empty then find out all of the unique names in the file

def file_validation(file_path):
    with open(file_path,"r") as file:
        try:
            columns = file.readline() #reads single line
            lines = file.readlines()  #reads multiple lines
            unique_rows = set()

            if not columns:
                raise Exception("File not found")
            if not lines:
                raise Exception("There is No data")
            
            for line in lines:
                try:
                    data = line.strip().split(",")
                    if len(data)<len(columns.split(",")):
                        raise Exception("value missing for a column")
                    
                    if not data[1].startswith('"') and data[1].endswith('"'):
                        raise ValueError(f"{line.strip()}:has datatype issue")
                    elif not data[3].startswith('"') and data[3].endswith('"'):
                        raise ValueError(f"{line.strip()}:has datatype issue")
                    else:
                        cleaned_name = data[1].strip('"').strip()
                        cleaned_gender = data[2].strip('"').strip()
                        # cleaned_data = f"{data[0]},{cleaned_name},{data[2]},{cleaned_gender}"
                        unique_rows.add(cleaned_name)
                except ValueError as e:
                    raise e
        except Exception as e:
            print(e)

    return unique_rows

print(file_validation("names_file.txt"))
                    


