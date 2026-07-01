import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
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