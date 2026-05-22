import pandas as pd 
from create_pdf import PDF
import numpy as np
import matplotlib.pyplot as plt

URL= "https://github.com/Mpho048/Mobile-Hardware-Specifications-Analysis"

df = pd.read_csv("test.csv")
total_rows,total_cols  = len(df),len(df.columns)
df.info()
print()
# Q1: How many devices in the dataset support both 4G and WiFi?
both_gw = len(df[(df["four_g"] == 1) & (df["wifi"] == 1)])

# Q2: What is the average battery power for phones that do NOT have a touch screen?
no_touch = df[df["touch_screen"] == 0]["battery_power"].mean()

# Q3: Identify the device (ID) with the highest RAM capacity.
high_ram_id = df.loc[df["ram"].idxmax(), "id"]

# Q4: Calculate the Screen Area (sc_h * sc_w) and find the average area for all devices.(rectangle = w× h)
avg_area = (df["sc_h"] * df["sc_w"]).mean()

# Q5: How many phones have a front camera (fc) with more megapixels than the primary camera (pc)?
fc_greater = (df["fc"] > df["pc"]).sum()


# Q6: What is the correlation between battery_power and talk_time?
corr_val = df["battery_power"].corr(df["talk_time"]) 

# Q7: Find the average clock_speed for dual-sim phones vs. single-sim phones.
all_sim = df.groupby("dual_sim")["clock_speed"].mean()

# Q8: How many devices have exactly 8 cores (n_cores)?
eight_cores = (df["n_cores"] == 8).sum()

# Q9: What is the total internal memory (int_memory) available across all 1,000 devices?
total_mem = df["int_memory"].sum()

# Q10: Find the ID of the thinnest phone (minimum m_dep).
thinnest_id = df.loc[df["m_dep"].idxmin(), "id"]

# Q11: How many phones support 3G but NOT 4G?
three_g_only = ((df["three_g"] == 1) & (df["four_g"] == 0)).sum()

# Q12: What is the average weight (mobile_wt) of phones with a screen height (sc_h) greater than 15cm?
heavy_large_screen = df[df["sc_h"] > 15]["mobile_wt"].mean()

# Q13: Calculate the pixel density proxy: (px_height * px_width) / (sc_h * sc_w).
df["pixel_density_proxy"] = (df["px_width"] * df["px_height"]) / (df["sc_h"] * df["sc_w"])

# Q14: How many devices have blue (Bluetooth) and a clock_speed over 2.5 GHz?
bt_high_speed = len(df[(df["blue"] == 1) & (df["clock_speed"] >= 2.5)])

# Q15: Compare the average RAM for phones with WiFi vs. phones without WiFi.
wifi_ram = df.groupby("wifi")["ram"].mean()

# Q16: What is the most common number of CPU cores in this dataset?
common_cores = df["n_cores"].mode()[0]

# Q17: Find the device with the largest pixel width (px_width).
max_px_width_id = df.loc[df["px_width"].idxmax(), "id"]

# Q18: How many phones have a battery_power between 1000 and 1500?
battery_range_count = df["battery_power"].between(1000, 1500).sum()

# Q19: Calculate the average talk_time for devices with more than 2GB (2048MB) of RAM.
high_ram_talktime = df[df["ram"] > 2048]["talk_time"].mean()

# Q20: Which device has the smallest screen width (sc_w)?
clean_min_width = df[df["sc_w"] > 0]["sc_w"].min()

# Q21: Find the average primary camera (pc) resolution for phones with 4G.
primary_c = df[df["four_g"] == 1]["pc"].mean()

# Q22: What percentage of the devices have a dual_sim capability?
percent_dual_sim = (len(df[df["dual_sim"] == 1]) / total_rows) * 100

# Q23: Identify devices where the front camera (fc) resolution is 0 megapixels.
zero_fc_count = len(df[df["fc"] == 0])

# Q24: How many devices weigh less than 100 grams (mobile_wt)?
phone_wt100 = len(df[df["mobile_wt"] < 100])

# Q25: Calculate the ratio of battery_power to talk_time for every device.
df["power_talk_ratio"] = df["battery_power"] / df["talk_time"]

# Q26: Group the devices by 'blue' and find the maximum clock_speed for each group.
max_speed_by_blue = df.groupby("blue")["clock_speed"].max()

# Q27: Find the device ID with the highest pixel height (px_height).
high_pixel_id = df.loc[df["px_height"].idxmax(), "id"]

# Q28: How many phones have exactly 4 cores and support 4G?
core_4g = len(df[(df["n_cores"] == 4) & (df["four_g"] == 1)])

# Q29: What is the median internal memory (int_memory) for this dataset?
middle_memory = df["int_memory"].median()

# Q30: Find the average battery_power for phones with a clock_speed less than 1.0.
low_clock_battery = df[df["clock_speed"] < 1.0]["battery_power"].mean()

# Q31: Identify the ID of the device that has the best battery-to-weight ratio.
df["battery_weight_ratio"] = df["battery_power"] / df["mobile_wt"]
best_ratio_id = df.loc[df["battery_weight_ratio"].idxmax(), "id"]

# Q32: How many devices have a screen width (sc_w) of 0? (Handle these as missing data).
missing_screen_widths = (df["sc_w"] == 0).sum()
# Replace 0 with np.nan
df["sc_w"] = df["sc_w"].replace(0, np.nan)

# Q33: Calculate the total 'Power Score': (battery_power * n_cores) / mobile_wt.
df["power_score"] = (df["battery_power"] * df["n_cores"]) / df["mobile_wt"]

# Q34: Which device has the highest sum of fc + pc megapixels?
df["total_camera_mp"] = df["fc"] + df["pc"]
best_camera_phone_id = df.loc[df["total_camera_mp"].idxmax(), "id"]

# Q35: Determine if high-RAM phones (>3000MB) are significantly heavier than low-RAM phones (<1000MB).
avg_wt_high_ram = df[df["ram"] > 3000]["mobile_wt"].mean()
avg_wt_low_ram = df[df["ram"] < 1000]["mobile_wt"].mean()

#================================
#Graphs Section 
#Bar graphs
plt.figure(figsize=(6, 3))
cores_distribution = df["n_cores"].value_counts().sort_index()
plt.bar(cores_distribution.index, cores_distribution.values, color='#2C3E50', edgecolor='black')
plt.title("Distribution of Mobile Microprocessor Cores", fontsize=10, fontweight='bold', color='#2C3E50')
plt.xlabel("Number of Cores", fontsize=8)
plt.ylabel("Total Count of Devices", fontsize=8)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()

graph_path = "cores_chart.png"
plt.savefig(graph_path, dpi=150)
plt.close()

#Scatter plot
plt.figure(figsize=(8,5))
plt.scatter(df["battery_power"], df["talk_time"], alpha=0.6)
plt.xlabel("Battery Power (mAh)")
plt.ylabel("Talk Time (Hours)")
plt.tight_layout()

scatter_path = "Scatter.png"
plt.savefig(scatter_path)
plt.close()

#Histogram
plt.figure(figsize=(8,5))
plt.hist(df["ram"], bins=20)
plt.xlabel("RAM (MB)")
plt.ylabel("Number of Devices")
plt.tight_layout()
hist_path = "hist.png"
plt.savefig(hist_path)
plt.close()

#Bar chart
plt.figure(figsize=(8,5))
ram_4g = df.groupby("four_g")["ram"].mean()
ram_4g.index = ["No 4G", "4G"]
ram_4g.plot(kind="bar")
plt.xlabel("4G")
plt.ylabel("Average RAM (MB)")

plt.tight_layout()
secbar_path = "Bar.png"
plt.savefig(secbar_path)
plt.close()
#================================

#Pdf report
pdf = PDF()
pdf.add_page()
pdf.Set_title("Mobile Hardware Specifications Report", bg_color=(44, 62, 80))

# 1 & 2. Preview and Source Code Section, choicing  columns 
preview_df = df[['id', 'battery_power', 'clock_speed', 'n_cores', 'ram']].head(5)
pdf.show_info(preview_df, url= URL)


# 3. Missing Values & Integrity Section
pdf.set_font("helvetica", "B", 11)
pdf.cell(0, 10, "3. Data Integrity & Missing Values Summary:", ln=True)

pdf.set_font("helvetica", "", 10)
pdf.write_txt(f"- Missing Data Vectors: The raw dataset contains 0 literal null configurations.")
pdf.write_txt(f"- Data Entry Issues: Detected {missing_screen_widths} data row fields registering a screen width of 0 cm.")
pdf.ln(5)


# 4. Core Hardware Insights Bullets
pdf.set_font("helvetica", "B", 11)
pdf.cell(0, 10, "4. Key Hardware Insights:", ln=True)
pdf.set_font("helvetica", "", 10)
pdf.write_txt(f"- Network Integration: {both_gw} devices support both 4G connectivity and WiFi functionality.")

pdf.write_txt(f"- Architecture Standards: Devices containing exactly 8 CPU cores account for  {eight_cores} total units.")

pdf.write_txt(f"- Screen Matrix: Average screen area  {avg_area:.2f} sq cm.")

pdf.write_txt(f"- Internal Storage Capacity:  The dataset contains a total of {total_mem:,} GB of internal storage capacity.")

pdf.write_txt(f"- Physical Hardware Metrics: highest battery-to-weight efficiency belongs to Device ID: {int(best_ratio_id)}.")
pdf.ln(5)


# 5. Reference Data Table Grouping
pdf.set_font("helvetica", "B", 11)
pdf.cell(0, 10, "5. Device Performance Comparison:", ln=True)
pdf.ln(2)

summary_table = pd.DataFrame({
    'Network Variant': ['Dual Sim Configurations', 'Single Sim Configurations'],
    'Average Processing Speed (GHz)': [all_sim.get(1, 0), all_sim.get(0, 0)],
    'Average Allocation Target (RAM)': [wifi_ram.get(1, 0), wifi_ram.get(0, 0)]
})# explain  get
pdf.create_table(summary_table, W=60, H=8)

# 6. Showcase Graphs Section
pdf.ln(5)
pdf.set_font("helvetica", "B", 11)
pdf.cell(0, 10, "6. Hardware Performance Visualizations:", ln=True)
pdf.ln(2)
# Pull the chart graphic into the layout canvas safely
pdf.image(graph_path, x=25, w=160)
pdf.ln(6)

bar_summary = """
This graph shows the distribution of CPU core
configurations across all mobile devices.

Most devices are concentrated between
mid-range and high-performance core counts,
indicating a strong focus on multitasking
and processing efficiency in the dataset.
"""
pdf.write_txt(bar_summary, multi=True)

pdf.add_page()
pdf.ln(5)
pdf.set_font("helvetica", "B", 11)
pdf.cell(0, 10, "7. Battery Capacity vs Talk Time Relationship:", ln=True)
pdf.ln(2)
pdf.image(scatter_path, x=25, w=160)
pdf.ln(6)

scatter_summary = """
This scatter plot explores the relationship
between battery capacity and device talk time.

The visualization shows no strong linear relationship
between the two variables,
suggesting that battery size alone does not fully determine talk duration.

Additional factors such as processor efficiency,
display usage, and hardware optimization
may also influence battery performance.
"""
pdf.write_txt(scatter_summary, multi=True)

pdf.add_page()
pdf.ln(5)
pdf.set_font("helvetica", "B", 11)
pdf.cell(0, 10, "8. RAM Capacity Distribution:", ln=True)
pdf.ln(2)
pdf.image(hist_path, x=25, w=160)
pdf.ln(6)

hist_summary = """
This histogram displays the distribution
of RAM capacities across the mobile device dataset.

The memory values are distributed across
a wide range of configurations,
indicating variation between entry-level,
mid-range, and higher-performance devices.

The spread suggests that the dataset contains
devices targeting multiple market segments.
"""
pdf.write_txt(hist_summary, multi=True)


pdf.add_page()
pdf.ln(5)
pdf.set_font("helvetica", "B", 11)
pdf.cell(0, 10, "9. Average RAM Allocation by 4G Connectivity:", ln=True)
pdf.ln(2)
pdf.image(secbar_path, x=25, w=160)
pdf.ln(6)
secbar_summary = """
This chart compares the average RAM allocation
between devices with and without 4G connectivity.

Devices supporting 4G networks generally
show higher memory capacities,
suggesting that newer network technologies
are associated with stronger hardware specifications.

The results reflect the relationship between
network capability and overall device performance tiers.
"""
pdf.write_txt(secbar_summary, multi=True)

pdf.add_page()
pdf.ln(5)
pdf.set_font("helvetica", "B", 11)
pdf.cell(0, 10, "10. Conclusion:", ln=True)
pdf.ln(2)
conclusion  = """
The analysis explored key hardware specifications
across a diverse range of mobile devices,
including processing capability, memory allocation,
battery performance, and connectivity features.

The report identified variations between
entry-level and high-performance devices,
while visualizations highlighted distribution patterns,
hardware relationships, and network-based differences.

This project demonstrates practical applications
of data cleaning, exploratory analysis,
feature engineering, visualization,
and automated PDF reporting using Python.

The cleaned dataset was exported for future analysis and reporting workflows.(cleaned_mobile_data.csv)
"""
pdf.write_txt(conclusion, multi = True )
df.to_csv("cleaned_mobile_data.csv", index=False)

# file locally
pdf.output("Mobile_Hardware_Specifications_Analysis.pdf")
print("Report compiled perfectly with embedded data graphs!")


