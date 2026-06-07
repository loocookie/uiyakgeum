import numpy as np
import plotly.graph_objects as go
import streamlit as st


st.title("KRX 장애 위약금 계산")

col1, col2 = st.columns((1, 1))
M = col1.slider("최대 위약금", min_value=0.1, max_value=10.0, value=2.0, step=0.1, format="%.1f")
T = col2.slider("최대 복구 시간", min_value=0.1, max_value=10.0, value=2.0, step=0.1, format="%.1f")
p = st.slider("비율", min_value=0.001, max_value=1.0, value=0.3, step=0.001, format="%.3f")
c = st.slider("인센티브", min_value=0.001, max_value=1.0, value=0.5, step=0.001, format="%.3f")

def f(t):
    a = p * (1 - c)
    return M * (a * (t / T) + (1 - a) * (t / T) ** (2 * (1 - a) / (p - a) - 1))


t = np.linspace(0, T, 501)
fig = go.Figure()
fig.add_trace(go.Scatter(
    x=t, y=M * t / T, mode="lines", name="전체 위약금",
    line=dict(color="black"), fill="tozeroy", fillcolor="rgba(0,0,0,0.1)",
))

fig.add_trace(go.Scatter(
    x=t, y=M * p * t / T, mode="lines", name="기존 위약금",
    line=dict(color="red"), fill="tozeroy", fillcolor="rgba(255,0,0,0.1)",
))

fig.add_trace(go.Scatter(
    x=t, y=f(t), mode="lines", name="개선 위약금",
    line=dict(color="blue"), fill="tozeroy", fillcolor="rgba(0,0,255,0.2)",
))
fig.add_annotation(
    x=T * (1 - p * 0.3), y=M * p * 0.3, yshift=20, showarrow=False,
    text=f"{p:.3f}",
    font=dict(color="blue"),
)
fig.update_xaxes(title="장애 복구 시간 (시간)", range=[0, T])
fig.update_yaxes(title="위약금 (억원)", range=[0, M])
st.plotly_chart(fig, width="stretch")
