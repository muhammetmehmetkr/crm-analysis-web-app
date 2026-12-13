import streamlit as st
from streamlit_option_menu import option_menu
import joblib
import warnings
import pandas as pd

warnings.filterwarnings("ignore")

# Power BI report URL
url = ""

with st.sidebar:
    selected = option_menu(None, ["Power BI Analysis", "Expected CLV","Information"],
                           icons=['graph-up-arrow', 'list-task','info-circle'],
                           menu_icon="cast", default_index=0, orientation="vertical")

if selected == "Power BI Analysis":
    st.markdown(
        f"""
        <style>        
        [data-testid="stHeader"] {{
        background: rgba(0,0,0,0);
        }}

        [data-testid="stToolbar"] {{
        right: 2rem;
        }}
        </style>
        <div style="margin-left: -350px;"> 
            <iframe 
                src="{url}" 
                width="1400" 
                height="750" 
                scrolling="yes" 
                frameborder="0">
            </iframe>
        </div>
        """,
        unsafe_allow_html=True
    )

if selected == 'Expected CLV':
    st.markdown("<h4 style='text-align: center;'>Customer Expected CLV Prediction</h4>", unsafe_allow_html=True)
    if 'inputs' not in st.session_state:
        st.session_state['inputs'] = {'expected_week': 1, 'recency': 0, 'frequency': 2, 'monetary': 0, 'T': 0}
    if 'results' not in st.session_state:
        st.session_state['results'] = {'bgf_result': None, 'ggf_result': None, 'cltv_value': None}

    bgf_model = joblib.load("model/bg_nbd_model.joblib")
    ggf_model = joblib.load("model/gg_model.joblib")

    st.session_state.inputs['expected_week'] = st.slider('Expected Week', 1, 24)
    st.session_state.inputs['T'] = st.number_input('Customer Age (Weekly)', min_value=0.0, step=0.1)
    st.session_state.inputs['recency'] = st.number_input('Last Order Date (Weekly)', min_value=0.0, max_value=st.session_state.inputs['T'],step=0.1)
    st.session_state.inputs['frequency'] = st.number_input('Total Orders', min_value=2.0, step=0.1)
    st.session_state.inputs['monetary'] = st.number_input('Avg. Total Revenue', min_value=1.0, step=0.1)


    st.markdown(
        """
        <style>
        .button-container {
            display: flex;
            justify-content: space-between;
        }
        .stButton button {
            width: auto;
            padding: 0.5rem 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Clear"):
            st.session_state['inputs'] = {'expected_week': 1, 'recency': 0, 'frequency': 2, 'monetary': 0, 'T': 0}
            st.session_state['results'] = {'bgf_result': None, 'ggf_result': None, 'cltv_value': None}
            st.rerun()

    with col2:
        if st.button("Calculate"):
            st.session_state.results['bgf_result'] = bgf_model.predict(
                                                                       st.session_state.inputs['expected_week'],
                                                                       st.session_state.inputs['frequency'],
                                                                       st.session_state.inputs['recency'],
                                                                       st.session_state.inputs['T']
                                                                       )
            st.session_state.results['ggf_result'] = ggf_model.conditional_expected_average_profit(st.session_state.inputs['frequency'],
                                                                                                    st.session_state.inputs['monetary'])

            inputs = pd.DataFrame({
                'frequency': [st.session_state.inputs['frequency']],
                'recency': [st.session_state.inputs['recency']],
                'T': [st.session_state.inputs['T']],
                'monetary': [st.session_state.inputs['monetary']],
            })

            st.session_state.results['cltv_value'] = ggf_model.customer_lifetime_value(bgf_model,
                                                                                       inputs['frequency'],
                                                                                       inputs['recency'],
                                                                                       inputs['T'],
                                                                                       inputs['monetary'],
                                                                                       time=st.session_state.inputs['expected_week']/4,
                                                                                       freq="W")  # Weekly frequency

    if st.session_state.results['bgf_result'] is not None:
        #st.markdown("<h6>Calculated Values:</h6>", unsafe_allow_html=True)
        #st.write("Customer's Expected Values:")
        st.write("Expected Purchase: ", round(st.session_state.results['bgf_result'], 2))
        st.write("Expected Average Profit: ", round(st.session_state.results['ggf_result'], 2))
        st.write("CLV Value: ", round(st.session_state.results['cltv_value'][0], 2))

if selected == 'Information':
    
    st.markdown(
        """
        ### Getting the output of the data

        On the Power BI Analysis page, if the user wants to print tables or visuals, an 'Info' page has been created to inform the user how to do this. 

        The user can download the output data in the desired format. To do this, the user needs to click on the 'Export Data' option. Then the user can select the file format Excel or CSV and get the data.
        """
    )

    
    st.image("images/export_data.png", caption="Data output process")
    st.write('\n')
    st.write('\n')
    st.write('\n')
    st.image("images/output_data.png", caption="File format selection")
