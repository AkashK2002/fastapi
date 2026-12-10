
import os
import requests
import streamlit as st

# --------------------------------
# Configuration
# --------------------------------

BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://fastapi-vww0.onrender.com/api/students"
).rstrip("/")

REQUEST_TIMEOUT = 60

st.set_page_config(
    page_title="Student Management",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Management System")
st.caption("Manage student records using FastAPI and TiDB Cloud")

# --------------------------------
# Helper Functions
# --------------------------------

def handle_response(response):
    try:
        data = response.json()
    except ValueError:
        data = {"message": response.text}

    if response.status_code in (200, 201):
        if data.get("success", True):
            return data, None
        return None, data.get("message") or data.get("error") or "Operation failed"

    if response.status_code == 404:
        return None, "Student not found or API endpoint does not exist."

    if response.status_code == 422:
        return None, f"Validation error: {data}"

    return None, data.get("detail") or data.get("message") or str(data)


def make_request(method, url, payload=None):
    try:
        with st.spinner("Processing request..."):

            if method == "GET":
                response = requests.get(
                    url,
                    timeout=REQUEST_TIMEOUT
                )

            elif method == "POST":
                response = requests.post(
                    url,
                    json=payload,
                    timeout=REQUEST_TIMEOUT
                )

            elif method == "PUT":
                response = requests.put(
                    url,
                    json=payload,
                    timeout=REQUEST_TIMEOUT
                )

            elif method == "DELETE":
                response = requests.delete(
                    url,
                    timeout=REQUEST_TIMEOUT
                )

            else:
                return None, "Unsupported HTTP method"

        return handle_response(response)

    except requests.exceptions.Timeout:
        return None, "Request timed out. Render may be waking up. Please retry."

    except requests.exceptions.ConnectionError:
        return None, "Unable to connect to the FastAPI backend."

    except requests.exceptions.RequestException as e:
        return None, f"Request error: {e}"


def validate_student(first_name, address, city):
    if not 3 <= len(first_name.strip()) <= 15:
        return "First Name must contain 3–15 characters."

    if not 3 <= len(address.strip()) <= 30:
        return "Address must contain 3–30 characters."

    if not 3 <= len(city.strip()) <= 20:
        return "City must contain 3–20 characters."

    return None


# --------------------------------
# Sidebar Navigation
# --------------------------------

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "View Students",
        "Add Student",
        "Update Student",
        "Delete Student"
    ]
)

st.sidebar.divider()

if st.sidebar.button("Check Backend Status", use_container_width=True):
    result, error = make_request(
        "GET",
        "https://fastapi-vww0.onrender.com/"
    )

    if error:
        st.sidebar.error(error)
    else:
        st.sidebar.success("Backend is running!")


# --------------------------------
# View Students
# --------------------------------

if menu == "View Students":

    st.header("📋 All Students")

    if st.button("🔄 Refresh Student List"):

        result, error = make_request(
            "GET",
            BASE_URL
        )

        if error:
            st.error(error)

        else:
            students = result.get("data", [])

            if students:
                st.success(f"Found {len(students)} student(s)")
                st.dataframe(
                    students,
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("No students found in the database.")

    st.caption("Click Refresh Student List to load the latest records.")


# --------------------------------
# Add Student
# --------------------------------

elif menu == "Add Student":

    st.header("➕ Add New Student")

    with st.form("add_student_form"):

        first_name = st.text_input(
            "First Name",
            max_chars=15
        )

        address = st.text_input(
            "Address",
            max_chars=30
        )

        city = st.text_input(
            "City",
            max_chars=20
        )

        submitted = st.form_submit_button(
            "Add Student",
            use_container_width=True
        )

        if submitted:

            error = validate_student(
                first_name,
                address,
                city
            )

            if error:
                st.warning(error)

            else:

                payload = {
                    "FirstName": first_name.strip(),
                    "Address": address.strip(),
                    "City": city.strip()
                }

                result, error = make_request(
                    "POST",
                    BASE_URL,
                    payload
                )

                if error:
                    st.error(error)

                else:
                    st.success(
                        result.get(
                            "message",
                            "Student added successfully!"
                        )
                    )

                    st.json(result)


# --------------------------------
# Update Student
# --------------------------------

elif menu == "Update Student":

    st.header("✏️ Update Student Details")

    with st.form("update_student_form"):

        person_id = st.number_input(
            "Student ID",
            min_value=1,
            step=1
        )

        first_name = st.text_input(
            "First Name",
            max_chars=15
        )

        address = st.text_input(
            "Address",
            max_chars=30
        )

        city = st.text_input(
            "City",
            max_chars=20
        )

        submitted = st.form_submit_button(
            "Update Student",
            use_container_width=True
        )

        if submitted:

            error = validate_student(
                first_name,
                address,
                city
            )

            if error:
                st.warning(error)

            else:

                payload = {
                    "FirstName": first_name.strip(),
                    "Address": address.strip(),
                    "City": city.strip()
                }

                result, error = make_request(
                    "PUT",
                    f"{BASE_URL}/{int(person_id)}",
                    payload
                )

                if error:
                    st.error(error)

                else:
                    st.success(
                        result.get(
                            "message",
                            "Student updated successfully!"
                        )
                    )

                    st.json(result)


# --------------------------------
# Delete Student
# --------------------------------

elif menu == "Delete Student":

    st.header("🗑️ Delete Student")

    person_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    confirm_delete = st.checkbox(
        "I confirm that I want to delete this student."
    )

    if st.button(
        "Delete Student",
        type="primary",
        use_container_width=True
    ):

        if not confirm_delete:
            st.warning("Please confirm before deleting.")

        else:

            result, error = make_request(
                "DELETE",
                f"{BASE_URL}/{int(person_id)}"
            )

            if error:
                st.error(error)

            else:
                st.success(
                    result.get(
                        "message",
                        "Student deleted successfully!"
                    )
                )

                st.json(result)


# --------------------------------
# Footer
# --------------------------------

st.divider()

st.caption(
    "Student Management System | "
    "Streamlit + FastAPI + TiDB Cloud"
)
