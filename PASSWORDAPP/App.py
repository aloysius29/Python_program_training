import streamlit as st
st.title("password analyser")
password=st.text_input("enter the password",type="password")
if st.button("validate"):
    upper=lower=digital=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
    if len(password)>=8 and upper and lower and special:
            st.success("strong password!")
    else:
            st.error("invalid password")
            if len(password)<8:
                st.write("must contain 8 letters")
            if not upper:
                st.write("must contain upper")
            if not lower:
                st.write("must contain lower")
            if not digit:
                st.write("must cintain digit")
            if not special:
                st.write("must contain special") 
            