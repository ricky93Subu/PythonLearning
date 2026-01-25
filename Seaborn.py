import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df1= pd.read_csv('ppfas_sample_analysis.csv') # Loading th Data Set
df2=pd.read_csv('sbi_flexi_cap_analysis.csv')
df3=pd.read_csv('aditya_birla_flexicap.csv')    
df4=pd.read_csv('hdfc_flexicap_analysis.csv') 
df5=pd.read_csv('icici_flexicap_analysis.csv')
print (df1.head()) # Displaying the first few rows of the dataset
print ( "Analysing the Data Set for Nav Analysis ")
"""
plt.scatter(data=df1,x='Date', y='NAV', color='green',s=10, marker="*") # Scatter Plot for Date vs NAV   
plt.scatter(data=df2,x='Date', y='NAV', color='blue',s=10, marker="*")
plt.scatter(data=df3,x='Date', y='NAV', color='red',s=10, marker="*") # Scatter Plot for Date vs NAV
plt.scatter(data=df4,x='Date', y='NAV', color='navy',s=10, marker="*") # Scatter Plot for Date vs NAV
plt.scatter(data=df5,x='Date', y='NAV', color='purple',s=10, marker="*") # Scatter Plot for Date vs NAV
plt.title('Date vs Annual Return Scatter Plot')
plt.xlabel('Date')
plt.ylabel('NAV')
plt.xticks(rotation=45)
plt.show()"""


"""# Plto XIRR across funds

sns.lineplot(data=df1,x='Date', y='XIRR %', color='green') # Scatter Plot for Date vs NAV   
sns.lineplot(data=df2,x='Date', y='XIRR %', color='blue')
sns.lineplot(data=df3,x='Date', y='XIRR %', color='red') # Scatter Plot for Date vs NAV
sns.lineplot(data=df4,x='Date', y='XIRR %', color='navy') # Scatter Plot for Date vs NAV
sns.lineplot(data=df5,x='Date', y='XIRR %', color='purple') # Scatter Plot for Date vs NAV
plt.title('Date vs Annual Return Line Plot')
plt.xlabel('Date')
plt.ylabel('XIRR % vs NAV')
sns.lineplot(data=df1,x='Date', y='NAV', color='green') # Scatter Plot for Date vs NAV   
sns.lineplot(data=df2,x='Date', y='NAV', color='blue')
sns.lineplot(data=df3,x='Date', y='NAV', color='red') # Scatter Plot for Date vs NAV
sns.lineplot(data=df4,x='Date', y='NAV', color='navy') # Scatter Plot for Date vs NAV
sns.lineplot(data=df5,x='Date', y='NAV', color='purple') # Scatter Plot for Date vs NAV
plt.title('Date vs Annual Return Line Plot')
plt.xlabel('Date')
plt.show()"""

"""Multi Plot Grid using Seaborn"""


# Load your CSVs
ppfas = pd.read_csv("ppfas_sample_analysis.csv")
hdfc = pd.read_csv("hdfc_flexicap_analysis.csv")
kotak = pd.read_csv("kotak_flexicap_analysis.csv")
sbi = pd.read_csv("sbi_flexi_cap_analysis.csv")
icici = pd.read_csv("icici_flexicap_analysis.csv")
birla = pd.read_csv("aditya_birla_flexicap.csv")

# Add Fund column
ppfas["Fund"] = "PPFAS"
hdfc["Fund"] = "HDFC"
kotak["Fund"] = "Kotak"
sbi["Fund"] = "SBI"
icici["Fund"] = "ICICI"
birla["Fund"] = "Aditya Birla"

# Combine into one DataFrame
df = pd.concat([ppfas, hdfc, kotak, sbi, icici, birla])

# Reset index to avoid duplicate labels
df = df.reset_index(drop=True)

# Rename columns to simpler names
df = df.rename(columns={"Annual Return %": "Annual_Return",
                        "CAGR %": "CAGR",
                        "XIRR %": "XIRR"})

# Drop duplicate columns if any
df = df.loc[:, ~df.columns.duplicated()]

# --- Multi-panel visualization ---
fig, axes = plt.subplots(2, 2, figsize=(14,10))

# 1. NAV Growth (Line Plot)
sns.lineplot(x="Date", y="NAV", hue="Fund", data=df, ax=axes[0,0])
axes[0,0].set_title("NAV Growth Over Time")

# 2. Annual Returns (Bar Plot)
sns.barplot(x="Fund", y="Annual_Return", data=df, ax=axes[0,1])
axes[0,1].set_title("Annual Returns Comparison")

# 3. Return Distribution (Box Plot)
sns.boxplot(x="Fund", y="Annual_Return", data=df, ax=axes[1,0])
axes[1,0].set_title("Return Distribution (Volatility)")

# 4. Correlation Heatmap
pivot = df.pivot(index="Date", columns="Fund", values="NAV")
corr = pivot.corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", ax=axes[1,1])
axes[1,1].set_title("Correlation Between Funds")

plt.tight_layout()
plt.show()
