import streamlit as st
import joblib 

model=joblib.load("MyAI.pkl")
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏡",
    layout="wide"
)

st.markdown("""
<style>

/* Remove Top Black Bar */
[data-testid="stHeader"] {
    background: transparent;
}

/* Hide Streamlit Toolbar */
[data-testid="stToolbar"] {
    visibility: hidden;
    height: 0%;
}

/* Main Background */
.stApp {
    background-color: #F4F5FF;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #5738ff;
}

/* Sidebar Text */
[data-testid="stSidebar"] * {
    color: white;
}

/* Main Heading */
h1, h2, h3 {
    color: #171B35 !important;
    font-weight: bold;
}

/* Buttons */
.stButton > button {
    background-color: #573BFF;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
}
.stButton {
    display: flex;
    justify-content: center;
}

/* Button Hover */
.stButton > button:hover {
    background-color: #3924CC;
    color: white;
}

/* Input Fields */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: white;
    border-radius: 8px;
}

/* Cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: white;
    border-radius: 12px;
}
p {
    color: #000000 !important;
    font-size: 18px;
}
hr {
    border-color: black !important;
    border-width: 2px;
}
</style>
""", unsafe_allow_html=True)

st.title("🏠House price prediction")
st.write("Enter the details below to predict the estimated price of a house using Al.")
st.divider()
st.sidebar.image("Glossy Purple House Logo with Colorful Swooshes.png","AI Powered Real Estate Tool")
st.sidebar.title("House price Prediction")
st.sidebar.header("🏡 HOME")
st.subheader("📲Input Detail")

kpi1,kpi2,kpi3,kpi4=st.columns(4)
with kpi1:
    Location=st.selectbox("Choose Condition",["Dewas","Indore","Ujjain"])
with kpi2:
      Age_of_House=st.number_input('Enter Age of House:',min_value=0,max_value=100,step=1)
with kpi3:
     Area_sqft=st.number_input('Enter Area_sqft')
with kpi4:     
     Bedrooms=st.number_input('Enter Bedrooms Number',min_value=1,max_value=10,step=1)
if st.button('Submit'):


    st.divider()
    data={
      "Ujjain":2,
      "Indore":1,
      "Dewas":0
}

    res=model.predict([[Area_sqft,Bedrooms,Age_of_House,data.get(Location)]])
    col1,col2=st.columns(2)

    with col1:
         st.image("Modern Villa Price Prediction Banner.png")
         
    with col2:
        st.success("Prediction Result 👇")
        st.header(f"₹ {float(res[0]):,.2f}L")
        st.divider()
        st.write("Your input Summary")
        col1,col2,col3,col4=st.columns(4)
        with col1:
            st.write("📍Location ")
            st.write(Location)
        with col2:
                    st.write("📆 Age of House ")
                    st.write(Age_of_House)
        with col3:
                    st.write("▣ Area_sqft ")
                    st.write(Area_sqft)
        with col4:
                    st.write("🛌 Bedrooms ")
                    st.write(Bedrooms)
        