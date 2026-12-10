import os
import requests
import streamlit as st

BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://fastapi-vww0.onrender.com"
).rstrip("/")
REQUEST_TIMEOUT = 60  # Allows Render free tier time to wake up

st.set_page_config(page_title="Student Management", page_icon="🎓")
st.title("🎓 Student Management System")

menu = st.sidebar.selectbox(
    "Select Operation",
    ["View Students", "Add Student", "Update Student", "Delete Student"]
)

# -----------------------------
# View Students
# -----------------------------
if menu == "View Students":
    st.header("All Students")

    if st.button("Refresh List"):
        st.rerun()

    try:
        with st.spinner("Fetching students from server..."):
            response = requests.get(BASE_URL, timeout=REQUEST_TIMEOUT)

        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                students = data.get("data", [])
                if students:
                    st.dataframe(students, use_container_width=True)
                else:
                    st.info("No students found in the database.")
            else:
                st.error(data.get("message", "Failed to fetch students."))
        else:
            st.error(f"Server Error ({response.status_code}): {response.text}")

    except requests.exceptions.Timeout:
        st.warning("The server took too long to wake up. Please click 'Refresh List' to try again.")
    except Exception as e:
        st.error(f"Connection error: {e}")


# -----------------------------
# Add Student
# -----------------------------
elif menu == "Add Student":
    st.header("Add Student")

    first_name = st.text_input("First Name (3–15 chars)", max_chars=15)
    address = st.text_input("Address (3–30 chars)", max_chars=30)
    city = st.text_input("City (3–20 chars)", max_chars=20)

    if st.button("Add Student"):
        if len(first_name.strip()) < 3 or len(address.strip()) < 3 or len(city.strip()) < 3:
            st.warning("First Name, Address, and City must each be at least 3 characters long.")
        else:
            payload = {
                "FirstName": first_name.strip(),
                "Address": address.strip(),
                "City": city.strip()
            }
            try:
                with st.spinner("Adding student..."):
                    response = requests.post(BASE_URL, json=payload, timeout=REQUEST_TIMEOUT)

                if response.status_code == 200:
                    res_data = response.json()
                    if res_data.get("success"):
                        st.success(res_data.get("message", "Student Added Successfully"))
                        st.json(res_data)
                    else:
                        st.error(res_data.get("error") or res_data.get("message", "Insert failed"))
                else:
                    st.error(f"Error ({response.status_code}): {response.text}")
            except Exception as e:
                st.error(f"Connection error: {e}")


# -----------------------------
# Update Student
# -----------------------------
elif menu == "Update Student":
    st.header("Update Student")

    person_id = st.number_input("Student ID", min_value=1, step=1)
    first_name = st.text_input("First Name (3–15 chars)", max_chars=15)
    address = st.text_input("Address (3–30 chars)", max_chars=30)
    city = st.text_input("City (3–20 chars)", max_chars=20)

    if st.button("Update Student"):
        if len(first_name.strip()) < 3 or len(address.strip()) < 3 or len(city.strip()) < 3:
            st.warning("First Name, Address, and City must each be at least 3 characters long.")
        else:
            payload = {
                "FirstName": first_name.strip(),
                "Address": address.strip(),
                "City": city.strip()
            }
            try:
                with st.spinner("Updating student..."):
                    response = requests.put(
                        f"{BASE_URL}/{int(person_id)}",
                        json=payload,
                        timeout=REQUEST_TIMEOUT
                    )

                if response.status_code == 200:
                    res_data = response.json()
                    if res_data.get("success"):
                        st.success(res_data.get("message", "Student Updated Successfully"))
                        st.json(res_data)
                    else:
                        st.error(res_data.get("message", "Student Not Found"))
                else:
                    st.error(f"Error ({response.status_code}): {response.text}")
            except Exception as e:
                st.error(f"Connection error: {e}")


# -----------------------------
# Delete Student
# -----------------------------
elif menu == "Delete Student":
    st.header("Delete Student")

    person_id = st.number_input("Student ID", min_value=1, step=1)

    if st.button("Delete Student"):
        try:
            with st.spinner("Deleting student..."):
                response = requests.delete(
                    f"{BASE_URL}/{int(person_id)}",
                    timeout=REQUEST_TIMEOUT
                )

            if response.status_code == 200:
                res_data = response.json()
                if res_data.get("success"):
                    st.success(res_data.get("message", "Student Deleted Successfully"))
                    st.json(res_data)
                else:
                    st.error(res_data.get("message", "Student Not Found"))
            else:
                st.error(f"Error ({response.status_code}): {response.text}")
        except Exception as e:
            st.error(f"Connection error: {e}")
