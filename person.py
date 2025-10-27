from dataclasses import dataclass


@dataclass
class Person:
    """
    Maps the columns of the given CSV file:
        - `id`: unique identifier of CSV row
        - `user_id`: identifier of the person
        - `first_name`: first name of the person
        - `last_name`: last name of the person
        - `sex`: gender of the person (e.g., Male, Female)
        - `email`: email address of the person
        - `phone`: phone number of the person
        - `date_of_birth`: date of birth of the person
        - `job_title`: job position name of the person
    """

    id: int
    user_id: str
    first_name: str
    last_name: str
    sex: str
    email: str
    phone: str
    date_of_birth: str
    job_title: str
