#
# import streamlit as st
# import langchain_helper
#
# st.title("Restaurant Name Generator")
#
# # Assign widget to variable to fix NameError
# cuisine = st.sidebar.selectbox("Pick a Cuisine", ("Indian", "Italian", "Mexican", "Arabic"))
# if cuisine:
#     response = langchain_helper.generate_restaurant_name_and_items(cuisine)
#     st.header(response['restaurant_name'].strip())
#
#     st.write("**Menu Items**")
#     # This splits the comma-separated string into a list
#     menu_items = response['menu_items'].split(",")
#     for item in menu_items:
#         # The 'f' string and strip() create the clean bullet look
#         st.write(f"• {item.strip()}")

from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import langchain_helper  # This must match your filename exactly

st.set_page_config(page_title="Restaurant Generator", layout="centered")

st.title("Restaurant Name Generator")

# Assigning to 'cuisine' variable fixes the NameError
cuisine = st.sidebar.selectbox("Pick a Cuisine", ("Indian", "Italian", "Mexican", "Arabic", "American"))

if cuisine:
    # Call the helper function
    response = langchain_helper.generate_restaurant_name_and_items(cuisine)

    # Display the Name prominently
    st.header(response['restaurant_name'])

    # Process and display the Menu Items as clean bullet points
    st.write("**Menu Items**")

    # Split the comma-separated string into a list
    menu_items = response['menu_items'].split(",")

    for item in menu_items:
        # Using f-strings and strip() creates the professional bullet-point look
        st.write(f"• {item.strip()}")