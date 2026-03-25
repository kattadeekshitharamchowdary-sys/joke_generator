import streamlit as st
st.title("Student Info App")

if "students" not in st.session_state:
    st.session_state.students=[]

menu=st.sidebar.selectbox("Menu", ["Add Student","View Students"])

if menu=="Add Student":
    with st.form("student_form"):
        name=st.text_input("Name")
        age=st.number_input("Age")

        submit=st.form_submit_button("Add")

    if submit:
        st.session_state.students.append((name, age))
        st.success("Student Added!")

elif menu=="View Students":
    st.write("### Student List")

    for s in st.session_state.students:
        st.write(f"Name:{s[0]}, Age:{s[1]}")
