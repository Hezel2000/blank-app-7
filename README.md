# 🎈 Blank app template

A simple Streamlit app template for you to modify!

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://blank-app-template.streamlit.app/)

### How to run it on your own machine

1. Install the requirements

   ```
   $ pip install -r requirements.txt
   ```

2. Run the app

   ```
   $ streamlit run streamlit_app.py
   ```

st.subheader("Kalibriergerade bestimmen")

st.latex(r"""
m =
\frac{
n\sum_{i=1}^{n} x_i y_i
-
\sum_{i=1}^{n} x_i \sum_{i=1}^{n} y_i
}{
n\sum_{i=1}^{n} x_i^2
-
\left(\sum_{i=1}^{n} x_i\right)^2
}
""")

st.latex(r"""
c = \bar{y} - m\bar{x}
""")