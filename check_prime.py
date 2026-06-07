import math
import streamlit as st

def check_prime(number):
    if number == 1:
        return st.write(f'Number {number} is not prime.')
    elif number == 2:
        return st.write(f'Number {number} is prime.')
    else:
        half = math.ceil(math.sqrt(number))
        print(half)
        for i in range(2, half + 1):
            if number % i == 0:
                return st.write('Number {} is not prime.'.format(number))

        return st.write('Number {} is prime.'.format(number))
