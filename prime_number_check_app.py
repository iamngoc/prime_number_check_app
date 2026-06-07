"""
This app help to check whether a number prime or not.
A prime number is a whole number greater than 1 that can only be divided evenly by 1 and itself.

User Design:
- Display name of application (st.title)
- field for enter the number (st.number_input)
- button to check number (st.button)
- field for display the result (st.write)

Function:
- User enter a number at the enter field
- user press the button to check
- app check the number internal
- app shows the result on the screen

Structure:

Prime_nunmber_check_app
|--- app.py # design UI and process interaction with user
|--- prime_number_check.py # function to check whether a number prime or not.
|--- requirements.txt
"""

import streamlit as st  # build interactive web interfaces for applications Python
import check_prime

def main():
    st.title('Prime Number Check') # set headline for app

    # set a field for entering number
    number = st.number_input('Enter a positive whole number >= 1 and <= 99999: ',min_value=1, max_value=99999)

    if st.button('Check Prime'):
        result = check_prime.check_prime(number)
        st.write(result)

if __name__ == '__main__':
    main()