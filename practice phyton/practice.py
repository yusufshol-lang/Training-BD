import logging

row = {"name":"Tom", "age":"25", "salary":"4000"}
table = [{"name":"Tom", "age":"25", "salary":"4000"},
            {"name":"James", "age":"24", "salary":"-1"},
            {"name":"Mark", "age":"20", "salary":"2000"},
            {"name":"Kane", "age":"", "salary":"1000"},
            {"name":"Sara", "age":"40", "salary":"7000"}]

logging.basicConfig(
filename="pipeline.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s" )

logger = logging.getLogger(__name__)

def is_numberf(x): 
    try: 
        float(x) 
        return True
    except ValueError: 
        return False

def validate_row(row):
    if row["age"].lstrip("-").isdigit() and int(row["age"]) >= 0 \
        and is_numberf(row["salary"]) and float(row["salary"]) >= 0.0:
        logger.info(f"Record:{row} was successfully validated.")
        return True
    else:
        logger.error(f"Record:{row} failed validation.")
        return False
    
def clean_row(row):
    name = row["name"].strip()
    age = int(row["age"]) if row["age"] != "" else 20
    salary = float(row["salary"]) if row["salary"] else 0
    return {
        "name": name,
        "age": age,
        "salary": salary
        }

def check_row(row):
    try:
        if float(row["salary"]) < 0:
            logger.error(f"Record:{row} failed cleaning {e}")
        else:
            logger.info(f"record:{row} was successfully cleaned.")
            return row
    except Exception as e:
        print("invalid salary")
        return None
    
clean_row(row)
check_row(row)    
if validate_row(row):
    print("successful!")
else:
    print("failed")


