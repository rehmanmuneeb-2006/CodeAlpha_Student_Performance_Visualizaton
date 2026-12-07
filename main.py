import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual theme
sns.set_theme(style="whitegrid")

# Create output directory for charts
os.makedirs("visualizations", exist_ok=True)

# Load dataset
df = pd.read_csv("StudentsPerformance.csv")

# Calculate average score across all three subjects
df["average_score"] = df[["math score", "reading score", "writing score"]].mean(axis=1)

print("Dataset loaded successfully. Generating visualizations...")

# 1. Average Score by Subject (Bar Chart)
plt.figure(figsize=(8, 5))
avg_scores = df[["math score", "reading score", "writing score"]].mean()
sns.barplot(x=avg_scores.index, y=avg_scores.values, hue=avg_scores.index, palette="viridis", legend=False)
plt.title("Average Score by Subject", fontsize=14, fontweight="bold")
plt.ylabel("Average Score")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("visualizations/1_average_scores_by_subject.png", dpi=300)
plt.close()

# 2. Impact of Test Preparation Course (Box Plot)
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="test preparation course", y="average_score", hue="test preparation course", palette="Set2", legend=False)
plt.title("Impact of Test Preparation Course on Average Score", fontsize=14, fontweight="bold")
plt.xlabel("Test Preparation Course")
plt.ylabel("Average Score")
plt.tight_layout()
plt.savefig("visualizations/2_test_prep_impact.png", dpi=300)
plt.close()

# 3. Performance Comparison by Gender (Grouped Bar Chart)
plt.figure(figsize=(8, 5))
gender_scores = df.groupby("gender")[["math score", "reading score", "writing score"]].mean().reset_index()
gender_melted = gender_scores.melt(id_vars="gender", var_name="Subject", value_name="Score")
sns.barplot(data=gender_melted, x="Subject", y="Score", hue="gender", palette="coolwarm")
plt.title("Performance Comparison by Gender", fontsize=14, fontweight="bold")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("visualizations/3_gender_performance.png", dpi=300)
plt.close()

# 4. Math Score vs. Reading Score (Scatter Plot)
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="math score", y="reading score", hue="gender", alpha=0.7)
plt.title("Math Score vs. Reading Score", fontsize=14, fontweight="bold")
plt.xlabel("Math Score")
plt.ylabel("Reading Score")
plt.tight_layout()
plt.savefig("visualizations/4_math_vs_reading.png", dpi=300)
plt.close()

# 5. Combined Summary Dashboard (2x2 Grid)
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Student Performance Data Visualization Dashboard", fontsize=18, fontweight="bold")

sns.barplot(x=avg_scores.index, y=avg_scores.values, hue=avg_scores.index, palette="viridis", legend=False, ax=axes[0, 0])
axes[0, 0].set_title("Average Score by Subject")
axes[0, 0].set_ylim(0, 100)

sns.boxplot(data=df, x="test preparation course", y="average_score", hue="test preparation course", palette="Set2", legend=False, ax=axes[0, 1])
axes[0, 1].set_title("Impact of Test Preparation Course")

sns.barplot(data=gender_melted, x="Subject", y="Score", hue="gender", palette="coolwarm", ax=axes[1, 0])
axes[1, 0].set_title("Performance by Gender")
axes[1, 0].set_ylim(0, 100)

sns.scatterplot(data=df, x="math score", y="reading score", hue="gender", alpha=0.7, ax=axes[1, 1])
axes[1, 1].set_title("Math Score vs. Reading Score")

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("visualizations/5_full_dashboard.png", dpi=300)
plt.close()

print("Done! All 5 PNG images saved in the 'visualizations' folder.")