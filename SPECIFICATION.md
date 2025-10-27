Perform the following steps:

1. Define a `Person` dataclass which will be a 1-1 mapping with `people.csv` columns
2. Load the people.csv rows into a list of `Person` objects
3. Define template strings for SQL statements (e.g. `"CREATE TABLE IF NOT EXISTS {table_name};"`)
4. Create `person` table in an SQLite database
5. Ingest the data contained in the list of `Person` objects into the created `person` table
6. Select all rows from the `person` table where job title contains the word "engineer"
7. Select all rows from the `person` table where persons are males named John (first name)
8. Remove all rows from the `person` table where persons are males named Todd (first name)
9. Update all rows in the `person` table where persons are females named Sheila (first name),
   set the first name to be Layla

---

Hints:

- `Person` should be a `@dataclass`, keep in mind that you might need to make `people.csv` columns lowercase first in
  order
  for mapping to work properly.
- Define template strings for `CREATE TABLE`, `SELECT`, `INSERT`, `UPDATE` and `DELETE` statements.
- Feel free to split your code into multiple scripts, where it seems logical to do so.
  For example:
    - `templates.py` (string templates),
    - `person.py` (`Person` dataclass),
    - `loader.py` (CSV loader function),
    - `main.py` (testing logic).