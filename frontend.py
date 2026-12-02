import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000/api/students"

st.set_page_config(page_title="Student Management", page_icon="🎓")

st.title("🎓 Student Management System")

menu = st.sidebar.selectbox(
    "Select Operation",
    ["View Students", "Add Student", "Update Student", "Delete Student"]
)

# View Students
if menu == "View Students":

    st.header("All Students")

    try:
        response = requests.get(BASE_URL)

        if response.status_code == 200:
            data = response.json()

            if data["success"]:
                st.json(data["data"])
            else:
                st.error(data["message"])

        else:
            st.error("Failed to fetch students")

    except Exception as e:
        st.error(str(e))


# Add Student
elif menu == "Add Student":

    st.header("Add Student")

    first_name = st.text_input("First Name")
    address = st.text_input("Address")
    city = st.text_input("City")

    if st.button("Add Student"):

        payload = {
            "FirstName": first_name,
            "Address": address,
            "City": city
        }

        response = requests.post(BASE_URL, json=payload)

        if response.status_code == 200:
            st.success("Student Added Successfully")
            st.json(response.json())
        else:
            st.error(response.text)


# Update Student
elif menu == "Update Student":

    st.header("Update Student")

    person_id = st.number_input("Student ID", min_value=1)

    first_name = st.text_input("First Name")
    address = st.text_input("Address")
    city = st.text_input("City")

    if st.button("Update Student"):

        payload = {
            "FirstName": first_name,
            "Address": address,
            "City": city
        }

        response = requests.put(
            f"{BASE_URL}/{person_id}",
            json=payload
        )

        if response.status_code == 200:
            st.success("Student Updated Successfully")
            st.json(response.json())
        else:
            st.error(response.text)


# Delete Student
elif menu == "Delete Student":

    st.header("Delete Student")

    person_id = st.number_input(
        "Student ID",
        min_value=1,
        step=1
    )

    if st.button("Delete Student"):

        response = requests.delete(
            f"{BASE_URL}/{person_id}"
        )

        if response.status_code == 200:
            st.success("Student Deleted Successfully")
            st.json(response.json())
        else:
            st.error(response.text)