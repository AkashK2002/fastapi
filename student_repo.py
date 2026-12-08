import os
import mysql.connector

def get_connection():
    host = os.getenv("DB_HOST", "localhost")
    
    config = {
        "host": host,
        "port": int(os.getenv("DB_PORT", 3306)),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", "root"),
        "database": os.getenv("DB_NAME", "akash"),
    }

    # Enables TLS/SSL automatically when connecting to TiDB Cloud
    if "tidbcloud.com" in host:
        config["ssl_ca"] = os.getenv("SSL_CA_PATH", "/etc/ssl/certs/ca-certificates.crt")
        config["ssl_verify_cert"] = True

    return mysql.connector.connect(**config)



def get_persons():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM Persons"
    cursor.execute(query)

    persons = cursor.fetchall()

    cursor.close()
    connection.close()

    return {
        "success": True,
        "message": "Persons fetched successfully",
        "data": persons
    }


def insert_person(person):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO Persons
        (FirstName, Address, City)
        VALUES (%s, %s, %s)
    """

    cursor.execute(
        query,
        (
            person.FirstName,
            person.Address,
            person.City
        )
    )

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "success": True,
        "message": "Person inserted successfully",
        "data": person.dict()
    }

def update_person(person_id, person):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE Persons
    SET FirstName=%s,
        Address=%s,
        City=%s
    WHERE PersonID=%s
    """

    cursor.execute(
        query,
        (
            person.FirstName,
            person.Address,
            person.City,
            person_id
        )
    )

    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        connection.close()

        return {
            "success": False,
            "message": "Student Not Found"
        }

    cursor.close()
    connection.close()

    return {
        "success": True,
        "message": "Student Updated Successfully"
    }

def delete_person(person_id):
    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM Persons WHERE PersonID = %s"

    cursor.execute(query, (person_id,))

    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        connection.close()

        return {
            "success": False,
            "message": "Student Not Found"
        }

    cursor.close()
    connection.close()

    return {
        "success": True,
        "message": "Student Deleted Successfully"
    }