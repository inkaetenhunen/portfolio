"""Inka Tenhunen's technical portfolio."""
from pathlib import Path
import html

import streamlit as st

from content.data_projects import data_projects
from content.optimization_projects import optimization_projects
from content.software_projects import software_projects

st.set_page_config(page_title="Inka Tenhunen | Applied Mathematics & AI", page_icon="📐", layout="wide")

st.markdown("""
<style>
.block-container {max-width: 1150px; padding-top: 2rem; padding-bottom: 4rem;}
[data-testid="stHeader"] {background: transparent;}
.hero {padding: 2.5rem 0 1.8rem; border-bottom: 1px solid rgba(120,130,140,.28); margin-bottom: 2rem;}
.kicker {font-size: .79rem; letter-spacing: .09em; text-transform: uppercase; font-weight: 650; color: #568b85;}
.hero h1 {font-size: clamp(2.6rem, 6vw, 4.7rem); font-weight: 720; line-height: 1.04; letter-spacing: -.055em; margin: .65rem 0;}
.hero h2 {font-size: clamp(1.05rem, 2.2vw, 1.6rem); font-weight: 520; letter-spacing: -.015em; margin: .4rem 0 1rem;}
.hero p {max-width: 48rem; font-size: 1.05rem; line-height: 1.68; opacity: .88;}
.hero-links {display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 1.4rem;}
.hero-links a {display:inline-block; padding:.6rem 1rem; border: 1px solid #568b85; border-radius: .5rem; text-decoration:none; font-weight: 600; color: inherit;}
.hero-links a:first-child {background:#21675f; color: white; border-color:#21675f;}
.hero-links a:hover {text-decoration: underline;}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius: .8rem;}
.method-tags {display:flex; flex-wrap:wrap; gap:.3rem; padding:.2rem 0 .45rem;}
.method-tag {font-size:.77rem; padding:.23rem .55rem; background:rgba(86,139,133,.10); border:1px solid rgba(86,139,133,.35); border-radius: 999px;}
</style>
<div class="hero">
 <div class="kicker">Aalto University · Helsinki, Finland</div>
 <h1>Inka Tenhunen</h1>
 <h2>Applied mathematics, machine learning &amp; optimization</h2>
 <p>I study Mathematics and Systems Sciences at Aalto University and have industry experience as an AI Tools Engineer at u-blox. I am interested in understanding complex systems, modelling uncertainty, and developing algorithms that turn mathematical ideas into practical solutions.</p>
 <div class="hero-links">
  <a href="#selected-projects">Explore projects</a>
  <a href="https://github.com/inkaetenhunen" target="_blank" rel="noopener noreferrer">GitHub</a>
  <a href="mailto:inka.e.tenhunen@gmail.com">Email</a>
 </div>
</div>
""", unsafe_allow_html=True)


def tags(methods):
    labels = "".join(f'<span class="method-tag">{html.escape(str(method))}</span>' for method in methods)
    st.markdown(f'<div class="method-tags">{labels}</div>', unsafe_allow_html=True)


def project_card(title, question, approach, methods, note=None):
    with st.container(border=True):
        st.subheader(title)
        st.write(question)
        tags(methods)
        st.markdown("**Approach**")
        for item in approach:
            st.markdown(f"- {item}")
        if note:
            st.caption(note)


st.header("Selected projects", anchor="selected-projects")
st.caption("Selected academic work at the intersection of mathematical modelling, decision-making and machine learning.")

project_card(
    "Electricity demand forecasting & procurement optimization",
    "How can short-term demand forecasts support cost-efficient electricity procurement?",
    [
        "Modelled electricity consumption with ARIMA/SARIMA time-series methods, including daily seasonality and temperature as a potential explanatory variable.",
        "Compared forecasting performance using error metrics and residual diagnostics.",
        "Used forecasts to investigate procurement alternatives and trade-offs under constraints.",
    ],
    ["R", "Time series", "Optimization", "Excel Solver"],
    "Academic laboratory project. Quantitative results and full reproducibility materials are not yet published here.",
)

left, right = st.columns(2, gap="large")
with left:
    project_card(
        "Bayesian hierarchical modelling of company growth",
        "How does the association between public funding and subsequent revenue growth vary across industries?",
        [
            "Combined Business Finland funding information with company revenue data.",
            "Specified pooled and hierarchical regression models, controlling for baseline company size.",
            "Used Bayesian modelling to investigate parameter uncertainty and industry-level variation.",
        ],
        ["R", "Bayesian inference", "Hierarchical models", "MCMC"],
        "Course project. Observational associations are not necessarily causal; company-level source data are not republished.",
    )
with right:
    project_card(
        "Machine learning & sequential decision-making",
        "How do learning algorithms make decisions in uncertain environments?",
        [
            "Implemented and compared exploration strategies in multi-armed bandit exercises, including UCB.",
            "Worked with Q-learning in a discrete-state environment.",
            "Completed supervised learning, dimensionality reduction and clustering coursework.",
        ],
        ["Python", "Reinforcement learning", "Statistics", "Machine learning"],
        "Selected coursework. Code and evaluation figures will be added only where distribution is permitted.",
    )


def show_existing(project):
    with st.expander(project["title"]):
        st.write(project["summary"])
        tags(project["tools"])
        for item in project.get("details", []):
            st.markdown(f"- {item}")
        for image in project.get("images", []):
            path = Path(__file__).parent / image["path"]
            if path.is_file():
                st.image(str(path), caption=image.get("caption", ""), use_container_width=True)
        if project.get("findings"):
            st.markdown("**Observations**")
            for finding in project["findings"]:
                st.markdown(f"- {finding}")


st.header("Other technical work")
st.caption("Earlier academic and prototyping projects.")
for project in data_projects:
    show_existing(project)
for project in optimization_projects:
    if project["title"] != "Electricity Forecasting & Optimization":
        show_existing(project)
for project in software_projects:
    show_existing(project)

st.divider()
st.header("Experience")
with st.container(border=True):
    st.subheader("AI Tools Engineer · u-blox")
    st.caption("Industry experience")
    st.write("Role focused on language-model-based AI tools for technical documentation, supporting documentation workflows, content correctness checks, usability evaluation and feedback to engineering stakeholders.")
    tags(["Language models", "AI tools", "Technical documentation", "Evaluation"])
with st.container(border=True):
    st.subheader("Mathematics Teaching Assistant · Aalto University")
    st.write("Supported students in understanding mathematical concepts and solving problems through clear explanations and structured guidance.")

st.header("Technical toolkit")
col_a, col_b, col_c = st.columns(3)
with col_a:
    st.markdown("**Mathematical methods**")
    st.write("Optimization · stochastic processes · Bayesian inference · numerical modelling")
with col_b:
    st.markdown("**Machine learning & data**")
    st.write("Supervised learning · time series · statistical modelling · uncertainty")
with col_c:
    st.markdown("**Programming**")
    st.write("Python · R · MATLAB · SQL · Scala")

st.divider()
st.header("Get in touch")
st.write("I am interested in research, algorithm development and applied machine learning opportunities for summer 2027.")
st.markdown("[Email](mailto:inka.e.tenhunen@gmail.com)  ·  [GitHub](https://github.com/inkaetenhunen)")
