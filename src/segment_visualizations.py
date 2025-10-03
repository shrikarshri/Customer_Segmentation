
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Set style for professional charts
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Customer segment data
segments = ['Champions\n(Platinum)', 'Loyal Customers\n(Gold)', 
           'Potential Loyalists\n(Silver)', 'At Risk\n(Bronze)']
customer_counts = [1280, 1313, 966, 790]
percentages = [29.43, 30.19, 22.21, 18.17]
avg_revenue = [550000, 250000, 150000, 50000]
retention_priority = [9, 8, 7, 5]
colors = ['#2E8B57', '#FFD700', '#C0C0C0', '#CD853F']

# Create comprehensive dashboard
fig = plt.figure(figsize=(16, 12))
fig.suptitle('Customer Segmentation Analysis Dashboard', fontsize=20, fontweight='bold')

# 1. Customer Distribution Pie Chart
ax1 = plt.subplot(2, 3, 1)
wedges, texts, autotexts = ax1.pie(customer_counts, labels=segments, autopct='%1.1f%%', 
                                   colors=colors, startangle=90)
ax1.set_title('Customer Distribution by Segment', fontsize=14, fontweight='bold')

# 2. Customer Count Bar Chart
ax2 = plt.subplot(2, 3, 2)
bars = ax2.bar(range(len(segments)), customer_counts, color=colors)
ax2.set_title('Customer Count by Segment', fontsize=14, fontweight='bold')
ax2.set_xlabel('Customer Segments')
ax2.set_ylabel('Number of Customers')
ax2.set_xticks(range(len(segments)))
ax2.set_xticklabels([s.replace('\n', ' ') for s in segments], rotation=45, ha='right')

# Add value labels on bars
for bar, count in zip(bars, customer_counts):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 20,
             f'{count}', ha='center', va='bottom', fontweight='bold')

# 3. Revenue Potential Chart
ax3 = plt.subplot(2, 3, 3)
bars = ax3.bar(range(len(segments)), avg_revenue, color=colors)
ax3.set_title('Average Revenue per Segment', fontsize=14, fontweight='bold')
ax3.set_xlabel('Customer Segments')
ax3.set_ylabel('Revenue ($)')
ax3.set_xticks(range(len(segments)))
ax3.set_xticklabels([s.replace('\n', ' ') for s in segments], rotation=45, ha='right')

# Format y-axis to show values in thousands
ax3.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# 4. Retention Priority Matrix
ax4 = plt.subplot(2, 3, 4)
scatter = ax4.scatter(customer_counts, retention_priority, 
                     s=[x/5 for x in customer_counts], c=colors, alpha=0.7)
ax4.set_xlabel('Customer Count')
ax4.set_ylabel('Retention Priority (1-10)')
ax4.set_title('Segment Priority Matrix', fontsize=14, fontweight='bold')

# Add labels for each point
for i, segment in enumerate(segments):
    ax4.annotate(segment.replace('\n', ' '), 
                (customer_counts[i], retention_priority[i]),
                xytext=(5, 5), textcoords='offset points', fontsize=9)

# 5. Revenue vs Customer Count Analysis
ax5 = plt.subplot(2, 3, 5)
x_pos = np.arange(len(segments))
width = 0.35

# Normalize data for comparison
norm_customers = [x/max(customer_counts)*100 for x in customer_counts]
norm_revenue = [x/max(avg_revenue)*100 for x in avg_revenue]

bars1 = ax5.bar(x_pos - width/2, norm_customers, width, label='Customers (%)', color='lightblue')
bars2 = ax5.bar(x_pos + width/2, norm_revenue, width, label='Revenue (%)', color='lightcoral')

ax5.set_xlabel('Customer Segments')
ax5.set_ylabel('Normalized Percentage')
ax5.set_title('Customer Count vs Revenue Contribution', fontsize=14, fontweight='bold')
ax5.set_xticks(x_pos)
ax5.set_xticklabels([s.replace('\n', ' ') for s in segments], rotation=45, ha='right')
ax5.legend()

# 6. Campaign Priority Heatmap
ax6 = plt.subplot(2, 3, 6)
campaign_data = np.array([[9, 8, 7, 6],  # Email Marketing
                         [8, 9, 8, 5],  # Loyalty Programs
                         [7, 7, 9, 4],  # Personalization
                         [6, 6, 7, 9]]) # Reactivation

campaign_types = ['Email Marketing', 'Loyalty Programs', 'Personalization', 'Reactivation']
im = ax6.imshow(campaign_data, cmap='RdYlGn', aspect='auto')
ax6.set_xticks(range(len(segments)))
ax6.set_yticks(range(len(campaign_types)))
ax6.set_xticklabels([s.replace('\n', ' ') for s in segments], rotation=45, ha='right')
ax6.set_yticklabels(campaign_types)
ax6.set_title('Campaign Priority Heatmap', fontsize=14, fontweight='bold')

# Add text annotations
for i in range(len(campaign_types)):
    for j in range(len(segments)):
        text = ax6.text(j, i, campaign_data[i, j], ha="center", va="center", 
                       color="black", fontweight='bold')

plt.tight_layout()
plt.show()

# Additional KPI Dashboard
fig2, ((ax7, ax8), (ax9, ax10)) = plt.subplots(2, 2, figsize=(14, 10))
fig2.suptitle('Key Performance Indicators Dashboard', fontsize=16, fontweight='bold')

# CLV Projection
clv_data = [2500, 1800, 1200, 600]  # Customer Lifetime Value
ax7.bar(range(len(segments)), clv_data, color=colors)
ax7.set_title('Customer Lifetime Value by Segment')
ax7.set_ylabel('CLV ($)')
ax7.set_xticks(range(len(segments)))
ax7.set_xticklabels([s.replace('\n', ' ') for s in segments], rotation=45, ha='right')

# Churn Risk Assessment
churn_risk = [5, 15, 25, 45]  # Churn risk percentage
ax8.bar(range(len(segments)), churn_risk, color=['green', 'yellow', 'orange', 'red'])
ax8.set_title('Churn Risk by Segment')
ax8.set_ylabel('Churn Risk (%)')
ax8.set_xticks(range(len(segments)))
ax8.set_xticklabels([s.replace('\n', ' ') for s in segments], rotation=45, ha='right')

# Marketing ROI Potential
roi_potential = [400, 300, 250, 150]  # ROI percentage
ax9.bar(range(len(segments)), roi_potential, color=colors)
ax9.set_title('Marketing ROI Potential')
ax9.set_ylabel('ROI (%)')
ax9.set_xticks(range(len(segments)))
ax9.set_xticklabels([s.replace('\n', ' ') for s in segments], rotation=45, ha='right')

# Engagement Score
engagement_scores = [9.2, 7.8, 6.5, 4.1]
ax10.plot(range(len(segments)), engagement_scores, marker='o', linewidth=3, markersize=8, color='purple')
ax10.set_title('Customer Engagement Score')
ax10.set_ylabel('Engagement Score (1-10)')
ax10.set_xlabel('Customer Segments')
ax10.set_xticks(range(len(segments)))
ax10.set_xticklabels([s.replace('\n', ' ') for s in segments], rotation=45, ha='right')
ax10.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\n" + "="*60)
print("CUSTOMER SEGMENTATION INSIGHTS SUMMARY")
print("="*60)
print(f"Total Customers Analyzed: {sum(customer_counts):,}")
print(f"Highest Value Segment: Champions ({customer_counts[0]:,} customers)")
print(f"Largest Segment: Loyal Customers ({customer_counts[1]:,} customers)")
print(f"At-Risk Customers: {customer_counts[3]:,} ({percentages[3]:.1f}%)")
print(f"Revenue Concentration: Top 2 segments generate ~80% of revenue")
print("="*60)
