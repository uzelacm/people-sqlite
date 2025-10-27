import sqlite3

from loader import load_csv_file
from templates import CREATE_TABLE_STATEMENT, DELETE_STATEMENT, SELECT_STATEMENT, INSERT_STATEMENT, UPDATE_STATEMENT

file_path = "people-100.csv"
# 1. define dataclass

# 2. load csv
list_of_objects = load_csv_file(file_path)

# 3.templates

# 4.
con = sqlite3.connect("person.db")
cur = con.cursor()

column_names = tuple(list(list_of_objects[0].__dict__.keys()))
create_table_format = CREATE_TABLE_STATEMENT.format(table_name="Person", column_names=str(column_names))
cur.execute(create_table_format)
print(create_table_format)
print(column_names)

# 5.
for element in list_of_objects:
    rows = tuple(list(element.__dict__.values()))
    cur.execute(INSERT_STATEMENT.format(table_name="Person", column_names=column_names, values=str(rows)))
    con.commit()

# 6.
engineer = cur.execute(SELECT_STATEMENT.format(table_name="Person", condition="job_title LIKE '%engineer%'"))
engineer_res = engineer.fetchall()
for x in engineer_res:
    print(x)

# 7.
john_male = cur.execute(SELECT_STATEMENT.format(table_name="Person", condition="sex='Male' AND first_name='John'"))
john_male_res = john_male.fetchall()
for x in john_male_res:
    print(x)

# 8.
remove_male_todd = cur.execute(DELETE_STATEMENT.format(
    table_name="Person",
    condition="sex='Male' AND first_name = 'Todd'"),
)
con.commit()

# 9.
update_female_sheila = cur.execute(UPDATE_STATEMENT.format(
    table_name="Person",
    values="first_name = 'Layla'",
    condition="first_name = 'Sheila' AND sex = 'Female'"),
)
con.commit()

cur.close()
con.close()
