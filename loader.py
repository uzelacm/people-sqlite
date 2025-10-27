import csv

from person import Person


def load_csv_file(file_path: str) -> list[Person]:
    """
    Loads CSV file into a list of `Person` objects
    and returns the list.

    :param file_path: Path to the CSV file
    :type file_path: str
    :return: List of Person objects
    :rtype: list[Person]
    """

    with open(file_path) as csv_file:
        reader = csv.DictReader(csv_file)
        return [
            Person(
                id=row.get("ID"),
                user_id=row.get("User ID"),
                first_name=row.get("First Name"),
                last_name=row.get("Last Name"),
                sex=row.get("sex"),
                email=row.get("email"),
                phone=row.get("phone"),
                date_of_birth=row.get("date_of_birth"),
                job_title=row.get("job_title"),
            )
            for row in reader
        ]
