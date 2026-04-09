import streamlit as st
st.set_page_config(page_title="BMI Calculator",page_icon="💪🏻",layout="centered")
st.title("🏋️‍♂️BMI Calculator")
st.write("Let's Calculate Your Body Mass Index [BMI]** And Understand what it Means")

st.header("✍🏻 Enter Your Details")

height = st.number_input("Enter Your Height in cm",min_value=90,max_value=200,value=170)
weight = st.number_input("Enter Your Weight in kg",min_value=0,max_value=300,value=85)


st.write(f'📏Your height : {height} in cm')
st.write(f'📌Your Weight : {weight} in kg')

if st.button("Calculate BMI"):
    h_m = height / 100
    bmi = weight / (h_m)**2

    st.success(f'Your BMI is **{bmi:.2f}**')

    # ✅ Move this inside
    if bmi < 18.5:
        category = 'Underweight 😔'
        color = '#70B581'

    elif 18.5 <= bmi < 25:
        category = 'Normal 🤩'
        color = '#994354'

    elif 25 <= bmi < 30:
        category = 'Overweight 😮‍💨'
        color = '#A96FBF'

    else:
        category = 'Obese 😱'
        color = '#6F92BF'

st.markdown( f"""
 <div style='background-color:{color};padding:15px;border-radius:10px;text-align:center'>
   <h3 style='color: #F5F5C1;'>Your BMI Category : {category}</h3>
     </div>
       """,
        unsafe_allow_html=True
    )
