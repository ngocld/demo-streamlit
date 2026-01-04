import streamlit as st
#from factorial import fact

def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n - 1)
    

def main():
    st.title("Factorial Calculator")
    # st.write("Enter a number")
    
    number = st.number_input("Enter a number:", min_value=0, max_value=900, step=1)
    
    if st.button("Calculate"):
        result = fact(number)
        st.success(f"The factorial of {number} is {result}")
        st.balloons()

if __name__ == "__main__":
    main()