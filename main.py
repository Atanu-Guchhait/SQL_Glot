import sqlglot
from sqlglot.expressions import Table, Column
from sqlglot.optimizer import optimize
import json


query = """
SELECT name, salary
FROM employees
WHERE salary > 50000;
"""
def apply_user_filters(query: str):
    try:
        tree = sqlglot.parse_one(query)
        print(tree)
        print(50 * "=")


        tree = tree.where("company_id = 1 AND branch_id = 2 AND company_branch_id = 1")
        print(tree.sql())
        print(50 * "=")


        optimized = optimize(tree)
        print(optimized.sql(dialect='mysql'))
        # print(repr(optimized))
        print(50 * "=")

        for table in tree.find_all(Table):
            print(table.name)

        print("=" * 50)
        for column in set(tree.find_all(Column)):
            print(column.name)    
    except Exception as e:
        print(e)    



with open("jwt_token.json", 'r') as f:
    user_claims = json.load(f)

def apply_user_filters(base_query: str, user_claims: dict) -> str:
    
    tree = sqlglot.parse_one(base_query)
    
    filter_segments = []
    for column, value in user_claims.items():
    
        clean_column = column.rstrip(":") 
        
    
        if isinstance(value, str):
            filter_segments.append(f"{clean_column} = '{value}'")
        else:
            filter_segments.append(f"{clean_column} = {value}")
                
    dynamic_where_clause = " AND ".join(filter_segments)
    
    return tree.where(dynamic_where_clause).sql(pretty=True)


print(apply_user_filters(query, user_claims))