import streamlit as st
import numpy as np
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="Personal Finance Calculator (UK)", layout="centered")
st.title("💰 Personal Finance Calculator – UK (£)")
st.markdown("Calculate budgets, savings growth, loan payments, and retirement projections in **British Pounds**. All calculations are client-side — no data is sent anywhere.")

tabs = st.tabs(["Monthly Budget", "Savings Growth", "Loan Calculator", "Retirement Projection"])

with tabs[0]:
    st.header("Monthly Budget Planner")
    income = st.number_input("Monthly Income (after tax)", min_value=0.0, value=2500.0, step=100.0, key="budget_income")
    col1, col2 = st.columns(2)
    with col1:
        rent = st.number_input("Rent/Mortgage", min_value=0.0, value=1200.0, key="rent")
        food = st.number_input("Food/Groceries", min_value=0.0, value=350.0, key="food")
        transport = st.number_input("Transportation", min_value=0.0, value=180.0, key="transport")
    with col2:
        utilities = st.number_input("Utilities", min_value=0.0, value=180.0, key="utilities")
        entertainment = st.number_input("Entertainment", min_value=0.0, value=150.0, key="ent")
        other = st.number_input("Other Expenses", min_value=0.0, value=250.0, key="other")
    
    total_expenses = rent + food + transport + utilities + entertainment + other
    savings = income - total_expenses
    
    st.metric("Total Monthly Expenses", f"£{total_expenses:,.2f}")
    st.metric("Remaining for Savings/Debt", f"£{savings:,.2f}", delta=f"£{savings:,.2f} vs income")
    
    if savings > 0:
        st.success(f"Great! You can save £{savings:,.2f} per month.")
    elif savings == 0:
        st.warning("You're breaking even.")
    else:
        st.error(f"You're overspending by £{-savings:,.2f} per month.")
    
    # Pie chart
    if income > 0:
        data = {
            "Category": ["Rent/Mortgage", "Food", "Transport", "Utilities", "Entertainment", "Other", "Savings"],
            "Amount": [rent, food, transport, utilities, entertainment, other, max(savings, 0)]
        }
        df_pie = pd.DataFrame(data)
        fig = px.pie(df_pie, values="Amount", names="Category", title="Monthly Budget Breakdown")
        st.plotly_chart(fig, use_container_width=True)

with tabs[1]:
    st.header("Savings Growth (Compound Interest)")
    principal = st.number_input("Initial Amount (£)", min_value=0.0, value=8000.0, step=1000.0, key="principal")
    monthly_add = st.number_input("Monthly Contribution (£)", min_value=0.0, value=300.0, step=50.0, key="monthly_add")
    rate = st.slider("Annual Interest Rate (%)", 0.0, 10.0, 4.5, key="rate_savings") / 100   # More realistic UK rates
    years = st.slider("Years to Grow", 1, 40, 10, key="years_savings")
    
    months = years * 12
    monthly_rate = rate / 12
    
    if monthly_rate > 0:
        fv_principal = principal * (1 + monthly_rate)**months
        fv_contrib = monthly_add * (((1 + monthly_rate)**months - 1) / monthly_rate)
    else:
        fv_principal = principal
        fv_contrib = monthly_add * months
    total = fv_principal + fv_contrib
    
    st.metric("Projected Total Savings", f"£{total:,.2f}")
    
    df_growth = pd.DataFrame({
        "Component": ["Initial Principal Growth", "Contributions Growth"],
        "Amount": [fv_principal, fv_contrib]
    })
    fig = px.bar(df_growth, x="Component", y="Amount", title="Breakdown of Future Value")
    st.plotly_chart(fig, use_container_width=True)

with tabs[2]:
    st.header("Loan/Mortgage Payment Calculator")
    loan_amount = st.number_input("Loan Amount (£)", min_value=0.0, value=250000.0, step=5000.0, key="loan_amount")
    annual_rate = st.slider("Annual Interest Rate (%)", 0.0, 12.0, 4.5, key="loan_rate") / 100   # Typical UK mortgage rate range
    years = st.slider("Loan Term (years)", 1, 40, 25, key="loan_years")   # Common UK mortgage term
    
    months = years * 12
    monthly_rate = annual_rate / 12
    
    if monthly_rate > 0:
        payment = loan_amount * (monthly_rate * (1 + monthly_rate)**months) / ((1 + monthly_rate)**months - 1)
    else:
        payment = loan_amount / months
    
    total_paid = payment * months
    interest = total_paid - loan_amount
    
    st.metric("Monthly Payment", f"£{payment:,.2f}")
    st.metric("Total Paid", f"£{total_paid:,.2f}")
    st.metric("Total Interest", f"£{interest:,.2f}")
    
    df_loan = pd.DataFrame({
        "Type": ["Principal", "Interest"],
        "Amount": [loan_amount, interest]
    })
    fig = px.pie(df_loan, values="Amount", names="Type", title="Principal vs Interest")
    st.plotly_chart(fig, use_container_width=True)

with tabs[3]:
    st.header("Retirement Savings Projection")
    current_age = st.number_input("Current Age", min_value=18, max_value=100, value=30, key="current_age")
    retire_age = st.number_input("Retirement Age", min_value=current_age + 1, max_value=100, value=67, key="retire_age")  # State pension age trend
    current_savings = st.number_input("Current Pension/Savings (£)", min_value=0.0, value=40000.0, key="current_savings")
    monthly_contrib = st.number_input("Monthly Contribution (£)", min_value=0.0, value=400.0, key="monthly_contrib")
    annual_return = st.slider("Expected Annual Return (%)", 0.0, 12.0, 5.5, key="return_rate") / 100   # Realistic for balanced portfolio
    
    years = retire_age - current_age
    months = years * 12
    monthly_rate = annual_return / 12
    
    if monthly_rate > 0:
        fv_current = current_savings * (1 + monthly_rate)**months
        fv_contrib = monthly_contrib * (((1 + monthly_rate)**months - 1) / monthly_rate)
    else:
        fv_current = current_savings
        fv_contrib = monthly_contrib * months
    projected = fv_current + fv_contrib
    
    st.metric("Projected Retirement Savings", f"£{projected:,.2f}")
    
    df_retire = pd.DataFrame({
        "Source": ["Current Savings Growth", "Future Contributions"],
        "Amount": [fv_current, fv_contrib]
    })
    fig = px.bar(df_retire, x="Source", y="Amount", title="Retirement Savings Breakdown")
    st.plotly_chart(fig, use_container_width=True)

st.caption("All calculations use standard financial formulas. Results are estimates only — consult a financial advisor or use official tools for real planning. UK version – January 2026")
