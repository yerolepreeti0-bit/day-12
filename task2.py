import matplotlib.pyplot as plt

# Data for bar chart
categories = ['Electronics', 'Clothing', 'Home']
sales = [300, 450, 200]

# Data for line plot (example trend data)
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
trend_sales = [200, 250, 300, 280, 350]

# Create figure
plt.figure(figsize=(10, 5))

# Subplot 1: Bar chart
plt.subplot(1, 2, 1)
plt.bar(categories, sales)
plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales")

# Subplot 2: Line plot
plt.subplot(1, 2, 2)
plt.plot(months, trend_sales, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

# Adjust layout to prevent overlap
plt.tight_layout()

# Show dashboard
plt.show()