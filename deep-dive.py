import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.gridspec import GridSpec

# LOAD DATA

df = pd.read_excel(r"C:\Users\priya\OneDrive\Desktop\Task-1\Cleaned_Dataset.xlsx")

# Convert Order_Date to datetime
df['Order_Date'] = pd.to_datetime(df['Order_Date'])


# CUSTOMER SEGMENTATION

def segment(total_sales):
    if total_sales > 200000:
        return 'High Value'
    elif total_sales > 100000:
        return 'Mid Value'
    else:
        return 'Low Value'

df['Customer_Segment'] = df['Total_Sales'].apply(segment)

# AGE GROUP
def age_group(age):
    if age < 25:
        return 'Young (18-24)'
    elif age < 35:
        return 'Young Adult (25-34)'
    elif age < 50:
        return 'Adult (35-49)'
    else:
        return 'Senior (50+)'

df['Age_Group'] = df['Age'].apply(age_group)


# KPIs
total_revenue = df['Total_Sales'].sum()
total_orders = len(df)
avg_order = df['Total_Sales'].mean()
top_product = df.groupby('Product')['Total_Sales'].sum().idxmax()
top_city = df.groupby('City')['Total_Sales'].sum().idxmax()

customer_orders = df.groupby('Customer_ID')['Order_ID'].count()
repeat = (customer_orders > 1).sum()
repeat_rate = repeat / len(customer_orders) * 100

# DASHBOARD
fig = plt.figure(figsize=(22, 14))
gs = GridSpec(3, 3, figure=fig)

fig.suptitle("ApexPlanet Sales Dashboard", fontsize=24, fontweight='bold')

# ---------------- KPI 1 ----------------

ax1 = fig.add_subplot(gs[0,0])
ax1.set_facecolor('#2E75B6')
ax1.axis('off')
ax1.text(0.5,0.60,f"₹{total_revenue/1e7:.2f} Cr",
         ha='center',fontsize=24,fontweight='bold',color='white')
ax1.text(0.5,0.30,"Total Revenue",
         ha='center',fontsize=14,color='white')

# ---------------- KPI 2 ----------------

ax2 = fig.add_subplot(gs[0,1])
ax2.set_facecolor('#ED7D31')
ax2.axis('off')
ax2.text(0.5,0.60,f"{total_orders}",
         ha='center',fontsize=24,fontweight='bold',color='white')
ax2.text(0.5,0.30,"Total Orders",
         ha='center',fontsize=14,color='white')

# ---------------- KPI 3 ----------------

ax3 = fig.add_subplot(gs[0,2])
ax3.set_facecolor('#1F3864')
ax3.axis('off')
ax3.text(0.5,0.60,f"₹{avg_order:,.0f}",
         ha='center',fontsize=24,fontweight='bold',color='white')
ax3.text(0.5,0.30,"Average Order Value",
         ha='center',fontsize=14,color='white')


# ---------------- Monthly Revenue ----------------
ax4 = fig.add_subplot(gs[1,0:2])

monthly = df.groupby(df['Order_Date'].dt.month)['Total_Sales'].sum()/1e6

months = ['Jan','Feb','Mar','Apr','May','Jun',
          'Jul','Aug','Sep','Oct','Nov','Dec']

ax4.bar(months, monthly.values, color='steelblue')
ax4.plot(months, monthly.values, marker='o',
         color='orange', linewidth=2)
ax4.set_title("Monthly Revenue Trend")
ax4.set_ylabel("Revenue (Millions)")


# ---------------- Segment Pie ----------------
ax5 = fig.add_subplot(gs[1,2])

segment_sales = df.groupby('Customer_Segment')['Total_Sales'].sum()

ax5.pie(segment_sales.values,
        labels=segment_sales.index,
        autopct='%1.1f%%',
        startangle=90)

ax5.set_title("Revenue by Customer Segment")

# ---------------- AOV Category ----------------
ax6 = fig.add_subplot(gs[2,0])

aov = df.groupby('Category')['Total_Sales'].mean()/1000

ax6.barh(aov.index, aov.values, color='green')
ax6.set_title("Average Order Value by Category")
ax6.set_xlabel("Thousands")

# ---------------- Heatmap ----------------
ax7 = fig.add_subplot(gs[2,1])

pivot = df.pivot_table(
    values='Total_Sales',
    index='Age_Group',
    columns='Customer_Segment',
    aggfunc='sum'
)/1e6

sns.heatmap(
    pivot,
    annot=True,
    cmap='Blues',
    ax=ax7,
    fmt=".1f"
)

ax7.set_title("Age Group vs Customer Segment")

# ---------------- Top Products ----------------
ax8 = fig.add_subplot(gs[2,2])

top_products = (
    df.groupby('Product')['Total_Sales']
      .sum()
      .sort_values(ascending=False)
      .head(5)
)

ax8.bar(top_products.index, top_products.values, color='purple')
ax8.set_title("Top 5 Products")
ax8.tick_params(axis='x', rotation=25)

plt.tight_layout(rect=[0,0,1,0.96])

plt.savefig("Sales_Dashboard.png", dpi=300)

plt.show()

# PRINT KPIs

print("\n========== KPI SUMMARY ==========")
print(f"Total Revenue     : ₹{total_revenue:,.2f}")
print(f"Total Orders      : {total_orders}")
print(f"Average Order     : ₹{avg_order:,.2f}")
print(f"Top Product       : {top_product}")
print(f"Top City          : {top_city}")
print(f"Repeat Rate       : {repeat_rate:.2f}%")
print("=================================")