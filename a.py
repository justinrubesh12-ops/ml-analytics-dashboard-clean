import streamlit as st
import base64
import pandas as pd
import plotly.express as px
import joblib as jb

# --- PAGE CONFIG ---
st.set_page_config(page_title="Cyberpunk ML Dashboard", layout="wide")

def set_neon_theme():
    try:
        with open("bg2.jpeg", "rb") as img:
            encoded = base64.b64encode(img.read()).decode()
    except:
        encoded = ""

    st.markdown(f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpeg;base64,{encoded}");
            background-size: cover;
            background-attachment: fixed;
        }}
        /* Neon Headers */
        h1 {{ color: #000000 !important; text-shadow: -1px -1px 0 #00E5FF, 1px -1px 0 #00E5FF, -1px 1px 0 #00E5FF, 1px 1px 0 #00E5FF, 0 0 10px #00E5FF, 0 0 20px #00E5FF !important; }}
        h2, h3 {{ color: #000000 !important; text-shadow: -1px -1px 0 #B026FF, 1px -1px 0 #B026FF, -1px 1px 0 #B026FF, 1px 1px 0 #B026FF, 0 0 10px #B026FF, 0 0 20px #B026FF !important; }}
        
        /* Direct Glow for Tables and Charts (No extra boxes) */
        [data-testid="stDataFrame"], [data-testid="stDataEditor"], .js-plotly-plot {{
            background-color: #000000 !important;
            border: 2px solid #B026FF !important;
            border-radius: 10px !important;
            box-shadow: 0 0 10px #B026FF, 0 0 20px rgba(176,38,255,0.5) !important;
        }}
        </style>
    """, unsafe_allow_html=True)

def apply_neon_chart(fig):
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig

set_neon_theme()

if "page" not in st.session_state: st.session_state.page = "home"

# --- PERSISTENT NAVIGATION ---
if st.session_state.page != "home":
    if st.button("🏠 RETURN TO HOME"):
        st.session_state.page = "home"
        st.rerun()

# --- PAGE CONTENT ---
if st.session_state.page == "home":
    st.markdown("<h1 style='text-align:center;'>ML CLASSIFICATION DASHBOARD</h1>", unsafe_allow_html=True)
    st.header("creator : JUSTIN R NADAR")
    st.divider()

    if st.button("VIEW STORY"):
        st.session_state.page = "SMALL_STORY"
        st.rerun()
elif st.session_state.page == "SMALL_STORY":
    st.header("STORY OVERVIEW")
    st.divider()
    
    # Wrapped in a div for the neon effect
    st.markdown('<div class="neon-box">', unsafe_allow_html=True)
    
    # st.subheader("Creation Story")
    # st.write("Predict employee attrition using machine learning and identify employees who are at risk of leaving.")
    st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>DEVELOPMENT STORY :=</h3>
            Predict employee attrition using machine learning and identify employees who are at risk of leaving.
            </div>''', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>BUSINESS PROBLEM :=</h3>
            Employee attrition leads to => | Recruitment Costs | => | Productivity Loss | => | Knowledge Gaps | => | increased Training Expenses |.
            </div>''', unsafe_allow_html=True)
    # st.header("Business Problem")
    # st.write(f"""Employee attrition leads to => Recruitment Costs => |Productivity Loss => |Knowledge Gaps => |increased Training Expenses.""")
    
    st.markdown("---")
    st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>MACHINE LEARNING PIPELINE :=</h3>
            The system performs Duplicate Removal | Missing Value Handling | => | Feature Encoding | => | Data Preprocessing | => | Hyperparameter  Optimization |..
            </div>''', unsafe_allow_html=True)
    # st.header("Machine Learning Pipeline")
    # st.write("The system performs Duplicate Removal , Missing Value Handling ,Feature Encoding ,Data Preprocessing ,Hyperparameter Optimization.")
    
    st.markdown("---")
    st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>ALGORITHM INCLUDED :=</h3>
            we use the algorithm based on classification family why because this project is more likly employe stay or leave like content so for that we use classification to predict empolyee leave or stay The algorithm we used :=  Logistic Regression SVM | KNN | Decision Tree | Random Forest | Extra Trees | Gaussian Naive Bayes.
            </div>''', unsafe_allow_html=True)
    # st.header("Algorithms Included")
    # st.write(f"we use the algorithm based on classification family why because this project is more likly employe stay or leave like content so for that we use classification to predict empolyee leave or stay The algorithm we used :=  Logistic Regression SVM | KNN | Decision Tree | Random Forest | Extra Trees | Gaussian Naive Bayes.")
    
    st.markdown("---")
    st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>EVALUATION METRICS :=</h3>
            for Models  evaluation i use the classification scoring method ,To find accuracy of the each model and aslo used to find the best model using := | Accuracy | | Precision | | Recall | | F1 Score |.
            </div>''', unsafe_allow_html=True)
    # st.header("Evaluation Metrics")
    # st.write("for Models  evaluation i use the classification scoring method ,To find accuracy of the each model and aslo used to find the best model using := Accuracy | Precision | Recall | F1 Score.")
    
    st.markdown("---")
    st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>PROJECT OUTCOME :=</h3>
            The platform identifies ==> best-performing model => | generates visual analytics | => | provides insights into attrition patterns |.
            </div>''', unsafe_allow_html=True)
    # 
    
    
    
    st.markdown('</div>', unsafe_allow_html=True) # End neon-box
    
    # Corrected button: removed the accidental space inside the string
    col1, col2 = st.columns(2)
    with col1:
        if st.button("GO TO RESULTS"):
            st.session_state.page = "result"
            st.rerun()
    with col2:
        if st.button("RETURN TO HOME"):
            st.session_state.page = "home"
            st.rerun()


elif st.session_state.page == "result":
    st.header("RESULTS OVERVIEW")
    try:
        opt = st.selectbox("Select View", ["comparison data fram", "best model dataframe"])
        df = pd.read_csv("classification_report") if opt == "comparison data fram" else pd.read_csv("best_model")
        st.dataframe(df, use_container_width=True) # Direct call, CSS handles the glow
    except: st.error("Files not found.")

    st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
    <h3>📊 DATA CLEANING REPORT</h3>
    Duplicate Handling: 29 removed | NaN Handling: 75 handled
    </div>''', unsafe_allow_html=True)
    
    if st.button("VIEW ANALYTICS"):
        st.session_state.page = "chart"
        st.rerun()

elif st.session_state.page == "chart":
    st.header("VISUAL ANALYTICS")
    try:
        clas_df = pd.read_csv("classification_report")
        options = st.selectbox("Select Chart", ["Bar Chart", "Scatter Chart", "Line Chart", "Heatmap"])
        if options == "Bar Chart": 
            fig = px.bar(clas_df, x="accuracy", y="model",title="Accuracy based bar chart :=")
            st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>BAR CHART REPORT :=</h3>
            In this bar chart , I am showcasing a horizontal bar chart used for Model Selection. The dashboard iterates through a suite of standard machine learning classifiers, calculates their accuracy metrics, and renders them in this visualization. By plotting 'Model' against 'Accuracy,' I created a quick, intuitive way to identify the top-performing algorithm—in this case, demonstrating the trade-offs between different modeling approaches.
            </div>''', unsafe_allow_html=True)
        elif options == "Scatter Chart": 
            fig = px.scatter(clas_df, x="precision", y="recall")
            st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>SCATTER CHART REPORT :=</h3>
            In this scatter chart, I have visualized the Precision-Recall trade-off for my machine learning models. Instead of looking at a single metric like accuracy, I plotted each model's precision against its recall to understand how well they balance identifying relevant instances (recall) versus minimizing false positives (precision). This is a more nuanced way to evaluate model performance, especially in scenarios where the cost of a false positive differs from the cost of a false negative.
            </div>''', unsafe_allow_html=True)
        elif options == "Line Chart": 
            fig = px.line(clas_df, x="model", y=["accuracy", "precision", "recall", "f1 score"])
            st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>LINE CHART REPORT :=</h3>
            In this line chart, I have used a line chart to perform a Multi-Metric Comparative Analysis of all the models in my dashboard. While individual bar or scatter charts can show one or two metrics, this line chart allows me to visualize the stability and behavior of four key metrics—accuracy, precision, recall, and F1-score—across all the models at once. It helps in spotting trends, such as where a model might have high accuracy but poor recall, or where the F1-score stays stable despite fluctuations in other metrics.
            </div>''', unsafe_allow_html=True)

        else: 
            fig = px.imshow(clas_df.set_index("model")[["accuracy", "precision", "recall", "f1 score"]], text_auto=True)
            st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>HEAD MAP REPORT :=</h3>
            In this head map chart, I have implemented a Heatmap Performance Matrix to provide a consolidated view of my machine learning pipeline. By representing the raw values of accuracy, precision, recall, and F1-score across all models in a color-coded grid, I can instantly identify which models excel in specific metrics and where they might be underperforming. This visualization is essential for quickly auditing model behavior and making data-backed decisions on which algorithms to tune or deploy
            </div>''', unsafe_allow_html=True)
        st.plotly_chart(apply_neon_chart(fig), use_container_width=True)
    except: st.error("Data missing.")
    if st.button("live prediction"):
        st.session_state.page = "predict"
        st.rerun()
elif st.session_state.page=="predict" :
    st.header("Prediction")
    st.divider()
    st.markdown('''<div style="background:black; border:2px solid #a020f0; border-radius:10px; padding:20px; box-shadow:0 0 15px #a020f0;">
            <h3>PREDICTION PAGE :=</h3>
            wlecome to this this page is use to show the live demo based on user choice we provide the prediction result that based on Attrition like in the probability based we give result the this person can leave the job or stay
            </div>''', unsafe_allow_html=True)
    model=jb.load(
        "best_attrition_model.pkl"
    )
    age = st.number_input(
    "Age",
    18,
    70,
    30
    )

    distance = st.number_input(
        "Distance From Home",
        0,
        50,
        5
    )

    satisfaction = st.slider(
        "Job Satisfaction",
        1,
        4,
        2
    )

    income = st.number_input(
        "Monthly Income",
        1000,
        50000,
        15000
    )

    companies = st.number_input(
        "Companies Worked",
        0,
        20,
        3
    )

    overtime = st.selectbox(
        "Overtime",
        ["No","Yes"]
    )

    salary_hike = st.number_input(
        "Percent Salary Hike",
        0,
        50,
        15
    )

    working_years = st.number_input(
        "Total Working Years",
        0,
        40,
        10
    )

    worklife = st.slider(
        "Work Life Balance",
        1,
        4,
        3
    )

    years_company = st.number_input(
        "Years At Company",
        0,
        40,
        5
    )

    years_role = st.number_input(
        "Years In Current Role",
        0,
        20,
        3
    )

    promotion = st.number_input(
        "Years Since Last Promotion",
        0,
        20,
        1
    )

    manager_years = st.number_input(
        "Years With Current Manager",
        0,
        20,
        3
    )
    if st.button("predict attrition"):
        overtime_value=1 if overtime=="Yes" else 0
        employee_df = pd.DataFrame({

            "Age":[age],

            "DistanceFromHome":[distance],

            "JobSatisfaction":[satisfaction],

            "MonthlyIncome":[income],

            "NumCompaniesWorked":[companies],

            "OverTime_Yes":[overtime_value],

            "PercentSalaryHike":[salary_hike],

            "TotalWorkingYears":[working_years],

            "WorkLifeBalance":[worklife],

            "YearsAtCompany":[years_company],

            "YearsInCurrentRole":[years_role],

            "YearsSinceLastPromotion":[promotion],

            "YearsWithCurrManager":[manager_years]

        })
        prediction=model.predict(employee_df)

        st.subheader("employee report :=")
        st.write(employee_df)
        if prediction[0]==1:
            st.error("empolyee likely to leave")
        else:
            st.success("empolyee will stay")
            st.markdown("""
    Recommendation:

    • Increase engagement

    • Review compensation

    • Discuss career growth

    """)    
# import streamlit as st
# import base64
# import pandas as pd
# import plotly.express as px

# def set_neon_theme():
#     try:
#         with open("bg2.jpeg", "rb") as img:
#             encoded = base64.b64encode(img.read()).decode()
#     except:
#         encoded = ""

#     # Ensure the CSS block is cleanly formatted
#     css = f"""
#     <style>
#     .stApp {{
#         background-image: url("data:image/jpeg;base64,{encoded}");
#         background-size: cover;
#         background-attachment: fixed;
#         background-position: center;
#     }}
#     h1 {{ color: #000000 !important; text-shadow: -1px -1px 0 #00E5FF, 1px -1px 0 #00E5FF, -1px 1px 0 #00E5FF, 1px 1px 0 #00E5FF, 0 0 10px #00E5FF, 0 0 20px #00E5FF !important; }}
#     h2, h3 {{ color: #000000 !important; text-shadow: -1px -1px 0 #B026FF, 1px -1px 0 #B026FF, -1px 1px 0 #B026FF, 1px 1px 0 #B026FF, 0 0 10px #B026FF, 0 0 20px #B026FF !important; }}
#     .neon-box {{
#         background-color: #000000 !important;
#         border: 2px solid #B026FF !important;
#         border-radius: 15px !important;
#         padding: 15px !important;
#         box-shadow: 0 0 15px #B026FF, 0 0 30px rgba(176,38,255,0.6) !important;
#         margin-bottom: 20px;
#     }}
#     .js-plotly-plot {{
#         border: 2px solid #B026FF !important;
#         border-radius: 15px !important;
#         box-shadow: 0 0 15px #B026FF !important;
#     }}
#     </style>
#     """
#     st.markdown(css, unsafe_allow_html=True)

# # background-image: url("data:image/jpeg;base64,{encoded}");    

# def apply_neon_chart(fig):
#     fig.update_layout(
#         template="plotly_dark",
#         paper_bgcolor="rgba(0,0,0,0)",
#         plot_bgcolor="rgba(0,0,0,0)",
#         font=dict(color="white")
#     )
#     return fig

# set_neon_theme()

# if "page" not in st.session_state: st.session_state.page = "home"

# # PERSISTENT HOME BUTTON
# if st.session_state.page != "home":
#     if st.button("RETURN TO HOME"):
#         st.session_state.page = "home"
#         st.rerun()

# # --- PAGES ---
# if st.session_state.page == "home":
#     st.markdown("<h1 style='text-align:center;'>ML CLASSIFICATION DASHBOARD</h1>", unsafe_allow_html=True)
#     if st.button("ENTER DASHBOARD"):
#         st.session_state.page = "about"
#         st.rerun()

# elif st.session_state.page == "about":
#     st.header("PROJECT OBJECTIVE")
#     if st.button("VIEW RESULTS"):
#         st.session_state.page = "result"
#         st.rerun()

# elif st.session_state.page == "result":
#     st.header("RESULTS OVERVIEW")
#     try:
#         # 1. Selectbox with Label
#         opt = st.selectbox("Select View", ["comparison data fram", "best model dataframe"])
        
#         # 2. Assign DataFrame based on selection
#         if opt == "comparison data fram":
#             df = pd.read_csv("classification_report")
#         else:
#             df = pd.read_csv("best_model")
            
#         # 3. Wrapped in the neon-box class to force the glow
#         st.markdown('<div class="neon-box">', unsafe_allow_html=True)
#         st.data_editor(df, disabled=True, use_container_width=True)
#         st.markdown('</div>', unsafe_allow_html=True)
        
#     except Exception as e:
#         st.error(f"Files missing or error loading data: {e}")

#     # Data Cleaning Report with matching neon styling
#     st.markdown("""
#     <div style="
#         background-color: black;
#         color: #00ff00;
#         padding: 20px;
#         border-radius: 15px;
#         border: 2px solid #a020f0;
#         box-shadow: 0 0 15px #a020f0, 0 0 30px rgba(160,32,240,0.5);
#         font-family: 'Courier New', monospace;
#     ">
#     <h3 style="color: #00ff00;">📊 DATA CLEANING REPORT</h3>
#     <b>Duplicate Handling</b><br>
#     Original Rows: 1500 | Cleaned: 1471 | Removed: 29<br><br>
#     <b>NaN Handling</b><br>
#     Original NaN: 75 | After Cleaning: 0 | Handled: 75
#     </div>
#     """, unsafe_allow_html=True)    
#     if st.button("VIEW ANALYTICS"):
#         st.session_state.page = "chart"
#         st.rerun()

# elif st.session_state.page == "chart":
#     st.header("VISUAL ANALYTICS")
#     try:
#         clas_df = pd.read_csv("classification_report")
#         options = st.selectbox("Select Chart", ["Bar Chart", "Scatter Chart", "Line Chart", "Heatmap"])
        
#         # CORRECTED CHART LOGIC
#         if options == "Bar Chart": 
#             fig = px.bar(clas_df, x="accuracy", y="model")
#         elif options == "Scatter Chart": 
#             fig = px.scatter(clas_df, x="precision", y="recall")
#         elif options == "Line Chart": 
#             fig = px.line(clas_df, x="model", y=["accuracy", "precision", "recall", "f1 score"])
#         else: # Heatmap
#             report_df = clas_df.set_index("model")[["accuracy", "precision", "recall", "f1 score"]]
#             fig = px.imshow(report_df, text_auto=True, aspect="auto")
        
#         st.plotly_chart(apply_neon_chart(fig), use_container_width=True)
#     except Exception as e:
#         st.error(f"Error loading charts: {e}")

# import streamlit as st
# import base64
# import pandas as pd
# import plotly.express as px
# def set_bg():
#     with open("bg2.jpeg", "rb") as img:
#         encoded = base64.b64encode(img.read()).decode()

# def apply_neon_theme(fig):

#     fig.update_layout(

#         paper_bgcolor="rgba(0,0,0,0)",

#         plot_bgcolor="rgba(15,15,30,0.85)",

#         font=dict(
#             color="white",
#             size=14
#         ),

#         title_font=dict(
#             color="#FF4FC3",
#             size=24
#         ),

#         xaxis=dict(
#             showgrid=True,
#             gridcolor="rgba(176,38,255,0.25)",
#             color="white"
#         ),

#         yaxis=dict(
#             showgrid=True,
#             gridcolor="rgba(176,38,255,0.25)",
#             color="white"
#         )
#     )

#     return fig

#     st.markdown(
#         f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/jpeg;base64,{encoded}");
#             background-size: cover;
#             background-position: center;
#             background-repeat: no-repeat;
#             background-attachment: fixed;
#         }}
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

# set_bg()

# st.markdown("""
# <style>

# /* =========================
#    MAIN TITLE
# ========================= */

# h1{
#     color:#00E5FF !important;
#     font-size:3rem !important;
#     font-weight:800 !important;

#     text-shadow:
#         0 0 10px #00E5FF,
#         0 0 20px #00E5FF,
#         0 0 30px #00E5FF;
# }

# /* =========================
#    SECTION HEADINGS
# ========================= */

# h2{
#     color:#FF2D95 !important;
#     font-weight:700 !important;

#     text-shadow:
#         0 0 10px #FF2D95,
#         0 0 20px #FF2D95;
# }

# /* =========================
#    SUB HEADINGS
# ========================= */

# h3{
#     color:#FF4FC3 !important;
#     font-weight:600 !important;

#     text-shadow:
#         0 0 8px #FF4FC3,
#         0 0 16px #FF4FC3;
# }

# /* =========================
#    BODY TEXT
# ========================= */

# p,
# div,
# label,
# span{
#     color:white !important;
# }

# /* =========================
#    BUTTONS
# ========================= */

# .stButton > button{

#     background:linear-gradient(
#         90deg,
#         #6A00FF,
#         #B026FF
#     );

#     color:white !important;

#     border:none;

#     border-radius:12px;

#     font-weight:bold;

#     padding:0.6rem 1.2rem;

#     box-shadow:
#         0 0 10px #B026FF,
#         0 0 20px #B026FF;

#     transition:0.3s;
# }

# .stButton > button:hover{

#     transform:scale(1.05);

#     box-shadow:
#         0 0 15px #B026FF,
#         0 0 30px #B026FF,
#         0 0 50px #B026FF;
# }

# /* =========================
#    SELECTBOX
# ========================= */

# .stSelectbox label{
#     color:white !important;
# }

# /* =========================
#    OVERLAY
# ========================= */

# .stApp::before{

#     content:"";

#     position:fixed;

#     top:0;
#     left:0;

#     width:100%;
#     height:100%;

#     background:rgba(0,0,0,0.45);

#     z-index:-1;
# }

# /* =========================
#    CONTAINERS
# ========================= */

# [data-testid="stVerticalBlock"]{
#     border-radius:15px;
# }

# /* =========================
#    DATAFRAME GLOW
# ========================= */

# [data-testid="stDataFrame"]{

#     border:2px solid #B026FF;

#     border-radius:15px;

#     overflow:hidden;

#     box-shadow:
#         0 0 10px #B026FF,
#         0 0 20px #B026FF,
#         0 0 40px rgba(176,38,255,0.7);
# }

# /* HEADER */

# [data-testid="stDataFrame"] th{

#     background:linear-gradient(
#         90deg,
#         #6A00FF,
#         #B026FF
#     );

#     color:white !important;

#     font-weight:bold;
# }

# /* CELLS */

# [data-testid="stDataFrame"] td{

#     background:rgba(10,10,25,0.85);

#     color:white !important;
# }

# /* =========================
#    PLOTLY CHART GLOW
# ========================= */

# .js-plotly-plot{

#     border:2px solid #B026FF;

#     border-radius:15px;

#     box-shadow:
#         0 0 10px #B026FF,
#         0 0 20px #B026FF,
#         0 0 40px rgba(176,38,255,0.7);

#     overflow:hidden;
# }

# /* =========================
#    METRIC CARDS
# ========================= */

# [data-testid="metric-container"]{

#     background:rgba(15,15,30,0.85);

#     border:2px solid #B026FF;

#     border-radius:15px;

#     padding:15px;

#     box-shadow:
#         0 0 10px #B026FF,
#         0 0 20px #B026FF;
# }

# /* =========================
#    SCROLLBAR
# ========================= */

# ::-webkit-scrollbar{
#     width:10px;
# }

# ::-webkit-scrollbar-track{
#     background:#111827;
# }

# ::-webkit-scrollbar-thumb{
#     background:#B026FF;
#     border-radius:20px;
# }

# ::-webkit-scrollbar-thumb:hover{
#     background:#FF4FC3;
# }

# </style>
# """, unsafe_allow_html=True)

# if st.button("CLEAR SESSION"):
#     st.session_state.clear()

# if "page" not in st.session_state:
#     st.session_state.page = "home"



# if st.session_state.page == "home":

#     st.markdown("""
#         <h1 style='text-align:center;'>
#          ML Classification Family Comparison Project
#         </h1>
#         """,unsafe_allow_html=True)

    
#     st.markdown("""
#     <h3 style='text-align:center;'>
#     Developed By Justin R Nadar
#     </h3>
#     """,unsafe_allow_html=True)

#     if st.button("click for more"):

#         st.session_state.page = "about"

#         st.write("Changed to:", st.session_state.page)

#         st.rerun()

# elif st.session_state.page == "about":

#     st.header("Project Objective")

#     st.write("""
#     Predict employee attrition using machine learning and identify
#     employees who are at risk of leaving the organization.
#     """)

#     st.divider()

#     st.header(" Business Problem")

#     st.write(f"""
#     Employee attrition can lead to:

#     • Recruitment Costs\n
#     • Productivity Loss\n
#     • Knowledge Gaps\n
#     • Increased Training Expenses
#     """)

#     st.divider()

#     st.header(" Machine Learning Pipeline")

#     st.write(f"""
#     The system automatically performs:

#     • Duplicate Removal\n
#     • Missing Value Handling\n
#     • Feature Encoding\n
#     • Data Preprocessing\n
#     • Hyperparameter Optimization
#     """)

#     st.divider()

#     st.header(" Algorithms Included")

#     st.write(f"""
#     • Logistic Regression\n
#     • Support Vector Machine (SVM)\n
#     • K-Nearest Neighbors (KNN)\n
#     • Decision Tree\n
#     • Random Forest\n
#     • Extra Trees\n
#     • Gaussian Naive Bayes
#     """)

#     st.divider()

#     st.header(" Evaluation Metrics")

#     st.write("""
#     Models are evaluated using:

#     • Accuracy\n
#     • Precision\n
#     • Recall\n
#     • F1 Score\n
#     """)

#     st.divider()

#     st.header(" Project Outcome")

#     st.write("""
#     The platform identifies the best-performing model,
#     generates visual analytics, and provides insights into
#     employee attrition patterns through an interactive dashboard.
#     """)
#     if st.button("for view result"):

#         st.session_state.page = "result"

#         st.rerun()
# elif st.session_state.page=="result":
#     st.header("REPORT OF ALL RESULT :=")
#     st.divider()
#     st.subheader("ALL CLASSIFICATION MODEL RESULT IN DATAFRAME ")
#     clas_df=pd.read_csv(r"C:/Users/justin/Downloads/ml study progress with code/ml related projectes/lindin mid tier project/classification_report")
#     best_df=pd.read_csv(r"C:/Users/justin/Downloads/ml study progress with code/ml related projectes/lindin mid tier project/best_model")
#     option=st.selectbox("click one",["model comparison" , "best model"])
#     if option =='model comparison':
#         st.dataframe(clas_df)
#     else:
#          st.dataframe(best_df)

#     st.markdown("""
#     <div style="
#         background-color:black;
#         color:#00ff00;
#         padding:20px;
#         border-radius:10px;
#         box-shadow: 0 0 15px #a020f0,
#                 0 0 30px #a020f0,
#                 0 0 45px #a020f0;
#         font-family:'Courier New', monospace;
#     ">
#     <h3>📊 DATA CLEANING REPORT</h3>

#     <b>Duplicate Handling</b><br>
#     Original Rows: 1500<br>
#     Rows After Cleaning: 1471<br>
#     Duplicates Removed: 29<br><br>

#     <b>NaN Handling</b><br>
#     Original NaN Count: 75<br>
#     After Cleaning: 0<br>
#     NaN Values Handled: 75
#     </div>
#     """, unsafe_allow_html=True)     
#     if st.button("view chart"):
#        st.session_state.page="chart"
#        st.rerun()

# elif st.session_state.page=="chart":
#     st.header("FINALL CHART SECTION := ")
#     st.divider()
#     st.subheader("here you can see the result based on chart") 
#     clas_df=pd.read_csv(r"C:/Users/justin/Downloads/ml study progress with code/ml related projectes/lindin mid tier project/classification_report")
#     options=st.selectbox("select any one",["bar chart","scatter chart","line chart","heatmap"])
#     if options == "bar chart": 
#       fig=px.bar(clas_df,
#                  x="accuracy",
#                  y="model",
#                  title="score comparision bar chart") 
#       st.plotly_chart(fig,use_container_width=True)
#     elif options== "scatter chart":
#         fig2=px.scatter(
#             clas_df,
#             x="precision",
#             y="recall",
#             title="precision vs recall"

#         )
#         st.plotly_chart(fig2,use_container_width=True)

#     elif options=="line chart":
#         fig3=px.line(clas_df,
#                      x="model",
#                      y=["accuracy","precision","recall","f1 score"],
#                      title="all scoring performance line chart")
#         st.plotly_chart(fig3,use_container_width=True)
#     else:
#         report_df=clas_df.set_index("model")[["accuracy","precision","recall","f1 score"]]
#         fig4=px.imshow(
#             report_df,
#             text_auto=True,
#             aspect="auto",
#             title="model performance heat map "
#         )
#         st.plotly_chart(fig4,use_container_width=True)
        