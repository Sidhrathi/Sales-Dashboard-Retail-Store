import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('archive (1)/train_cleaned.csv')
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y', errors='coerce')
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['Year-Month'] = df['Order Date'].dt.to_period('M').astype(str)
    df['DayOfWeek'] = df['Order Date'].dt.day_name()
    return df

df = load_data()

# Title
st.title("📊 Sales Analytics Dashboard")
st.markdown("---")

# Sidebar filters
st.sidebar.header("🔍 Filters")

# Year filter
years = sorted([int(y) for y in df['Year'].dropna().unique()])
selected_years = st.sidebar.multiselect(
    "Select Years",
    options=years,
    default=years
)

# Category filter
categories = df['Category'].unique()
selected_categories = st.sidebar.multiselect(
    "Select Categories",
    options=categories,
    default=categories
)

# Segment filter
segments = df['Segment'].unique()
selected_segments = st.sidebar.multiselect(
    "Select Segments",
    options=segments,
    default=segments
)

# Region filter
regions = df['Region'].unique()
selected_regions = st.sidebar.multiselect(
    "Select Regions",
    options=regions,
    default=regions
)

# Apply filters
filtered_df = df[
    (df['Year'].isin(selected_years)) &
    (df['Category'].isin(selected_categories)) &
    (df['Segment'].isin(selected_segments)) &
    (df['Region'].isin(selected_regions))
]

# Key Metrics
st.header("📈 Key Metrics")
col1, col2, col3, col4 = st.columns(4)

total_revenue = filtered_df['Sales'].sum()
total_orders = filtered_df['Order ID'].nunique()
total_customers = filtered_df['Customer ID'].nunique()
avg_order_value = total_revenue / total_orders if total_orders > 0 else 0

with col1:
    st.metric("Total Revenue", f"${total_revenue:,.2f}")
with col2:
    st.metric("Total Orders", f"{total_orders:,}")
with col3:
    st.metric("Total Customers", f"{total_customers:,}")
with col4:
    st.metric("Avg Order Value", f"${avg_order_value:,.2f}")

st.markdown("---")

# Charts Row 1
col1, col2 = st.columns(2)

with col1:
    st.subheader("📅 Monthly Revenue Trend")
    monthly_revenue = filtered_df.groupby('Year-Month')['Sales'].sum().reset_index()
    monthly_revenue = monthly_revenue.sort_values('Year-Month')
    
    fig_monthly = px.line(
        monthly_revenue,
        x='Year-Month',
        y='Sales',
        title="Revenue Over Time",
        labels={'Sales': 'Revenue ($)', 'Year-Month': 'Month'}
    )
    fig_monthly.update_traces(line_color='#1f77b4', line_width=3)
    fig_monthly.update_layout(
        xaxis_tickangle=-45,
        height=400,
        showlegend=False
    )
    st.plotly_chart(fig_monthly, use_container_width=True)

with col2:
    st.subheader("📊 Revenue by Category")
    category_revenue = filtered_df.groupby('Category')['Sales'].sum().reset_index()
    category_revenue = category_revenue.sort_values('Sales', ascending=False)
    
    fig_category = px.pie(
        category_revenue,
        values='Sales',
        names='Category',
        title="Revenue Distribution by Category"
    )
    fig_category.update_layout(height=400)
    st.plotly_chart(fig_category, use_container_width=True)

# Charts Row 2
col1, col2 = st.columns(2)

with col1:
    st.subheader("👥 Revenue by Customer Segment")
    segment_revenue = filtered_df.groupby('Segment')['Sales'].sum().reset_index()
    segment_revenue = segment_revenue.sort_values('Sales', ascending=False)
    
    fig_segment = px.bar(
        segment_revenue,
        x='Segment',
        y='Sales',
        title="Revenue by Segment",
        labels={'Sales': 'Revenue ($)', 'Segment': 'Customer Segment'},
        color='Segment',
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig_segment.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig_segment, use_container_width=True)

with col2:
    st.subheader("🗺️ Revenue by Region")
    region_revenue = filtered_df.groupby('Region')['Sales'].sum().reset_index()
    region_revenue = region_revenue.sort_values('Sales', ascending=False)
    
    fig_region = px.bar(
        region_revenue,
        x='Region',
        y='Sales',
        title="Revenue by Region",
        labels={'Sales': 'Revenue ($)', 'Region': 'Region'},
        color='Region',
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig_region.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig_region, use_container_width=True)

# Charts Row 3
col1, col2 = st.columns(2)

with col1:
    st.subheader("📦 Top 10 Products by Revenue")
    top_products = filtered_df.groupby('Product Name')['Sales'].sum().reset_index()
    top_products = top_products.sort_values('Sales', ascending=False).head(10)
    
    fig_products = px.bar(
        top_products,
        x='Sales',
        y='Product Name',
        orientation='h',
        title="Top Products",
        labels={'Sales': 'Revenue ($)', 'Product Name': 'Product'},
        color='Sales',
        color_continuous_scale='Blues'
    )
    fig_products.update_layout(height=400, yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig_products, use_container_width=True)

with col2:
    st.subheader("📈 Yearly Revenue Comparison")
    yearly_revenue = filtered_df.groupby('Year')['Sales'].sum().reset_index()
    yearly_revenue = yearly_revenue.sort_values('Year')
    
    fig_yearly = px.bar(
        yearly_revenue,
        x='Year',
        y='Sales',
        title="Revenue by Year",
        labels={'Sales': 'Revenue ($)', 'Year': 'Year'},
        color='Sales',
        color_continuous_scale='Greens'
    )
    fig_yearly.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig_yearly, use_container_width=True)

# Sub-category analysis
st.subheader("📋 Revenue by Sub-Category")
subcat_revenue = filtered_df.groupby('Sub-Category')['Sales'].sum().reset_index()
subcat_revenue = subcat_revenue.sort_values('Sales', ascending=False)

fig_subcat = px.bar(
    subcat_revenue,
    x='Sub-Category',
    y='Sales',
    title="Revenue by Sub-Category",
    labels={'Sales': 'Revenue ($)', 'Sub-Category': 'Sub-Category'},
    color='Sales',
    color_continuous_scale='Viridis'
)
fig_subcat.update_layout(height=500, xaxis_tickangle=-45)
st.plotly_chart(fig_subcat, use_container_width=True)

# Day of week analysis
col1, col2 = st.columns(2)

with col1:
    st.subheader("📅 Revenue by Day of Week")
    daily_revenue = filtered_df.groupby('DayOfWeek')['Sales'].sum().reset_index()
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    daily_revenue['DayOfWeek'] = pd.Categorical(daily_revenue['DayOfWeek'], categories=day_order, ordered=True)
    daily_revenue = daily_revenue.sort_values('DayOfWeek')
    
    fig_daily = px.bar(
        daily_revenue,
        x='DayOfWeek',
        y='Sales',
        title="Revenue by Day of Week",
        labels={'Sales': 'Revenue ($)', 'DayOfWeek': 'Day'},
        color='Sales',
        color_continuous_scale='Reds'
    )
    fig_daily.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig_daily, use_container_width=True)

with col2:
    st.subheader("🏆 Top 10 Customers by Revenue")
    top_customers = filtered_df.groupby(['Customer ID', 'Customer Name'])['Sales'].sum().reset_index()
    top_customers = top_customers.sort_values('Sales', ascending=False).head(10)
    top_customers['Customer'] = top_customers['Customer Name'] + ' (' + top_customers['Customer ID'] + ')'
    
    fig_customers = px.bar(
        top_customers,
        x='Sales',
        y='Customer',
        orientation='h',
        title="Top Customers",
        labels={'Sales': 'Revenue ($)', 'Customer': 'Customer'},
        color='Sales',
        color_continuous_scale='Purples'
    )
    fig_customers.update_layout(height=400, yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig_customers, use_container_width=True)

# Data table
st.markdown("---")
st.subheader("📊 Detailed Data Table")
st.dataframe(
    filtered_df[['Order Date', 'Customer Name', 'Segment', 'Category', 'Sub-Category', 'Product Name', 'Sales', 'Region']].head(100),
    use_container_width=True,
    height=400
)

# Footer
st.markdown("---")
st.markdown("**Dashboard created with Streamlit** | Data from cleaned sales dataset")

