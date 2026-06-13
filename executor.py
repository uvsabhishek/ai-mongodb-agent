from database import employees


def execute_operation(mql):

    operation = mql["operation"]

    # READ
    if operation == "find":

        data = list(
            employees.find(
                mql["filter"],
                {"_id": 0}
            )
        )

        return data

    # CREATE
    elif operation == "insert":

        document = mql["document"].copy()

        existing_employee = employees.find_one(
            {
                "name": document["name"]
            }
        )

        if existing_employee:

            return {
                "message": "Employee already exists"
            }

        employees.insert_one(document)

        return {
            "message": "Employee inserted successfully"
        }

    # UPDATE
    elif operation == "update":

        result = employees.update_many(
            mql["filter"],
            mql["update"]
        )

        return {
            "message": "Employees updated successfully",
            "modified_count": result.modified_count
        }

    # DELETE
    elif operation == "delete":

        result = employees.delete_many(
            mql["filter"]
        )

        return {
            "message": "Employees deleted successfully",
            "deleted_count": result.deleted_count
        }

    # INVALID OPERATION
    else:

        return {
            "error": "Invalid operation"
        }