"""
Visualizations Module
Create matplotlib visualizations for e-commerce analysis
"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd
import seaborn as sns
from datetime import datetime, timedelta


class EcommerceVisualizer:
    """Create visualizations for e-commerce data"""
    
    def __init__(self, df, output_dir='visualizations'):
        """
        Initialize visualizer
        
        Parameters:
        -----------
        df : pd.DataFrame
            Transaction data
        output_dir : str
            Directory to save visualizations
        """
        self.df = df.copy()
        self.output_dir = output_dir
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (14, 6)
    
    def plot_revenue_trend(self, period='D', filename='revenue_trend.png'):
        """Plot revenue over time"""
        daily_revenue = self.df.set_index('date')['total_amount'].resample(period).sum()
        
        fig, ax = plt.subplots(figsize=(14, 6))
        ax.plot(daily_revenue.index, daily_revenue.values, linewidth=2, color='#2E86AB')
        ax.fill_between(daily_revenue.index, daily_revenue.values, alpha=0.3, color='#2E86AB')
        
        ax.set_title('Revenue Trend Over Time', fontsize=16, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Revenue ($)', fontsize=12)
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_category_distribution(self, filename='category_distribution.png'):
        """Plot sales by category"""
        category_sales = self.df.groupby('category')['total_amount'].sum().sort_values(ascending=False)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = plt.cm.Set3(np.linspace(0, 1, len(category_sales)))
        bars = ax.bar(category_sales.index, category_sales.values, color=colors, edgecolor='black', linewidth=1.5)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'${height:,.0f}',
                   ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax.set_title('Sales by Product Category', fontsize=16, fontweight='bold')
        ax.set_xlabel('Category', fontsize=12)
        ax.set_ylabel('Total Sales ($)', fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_top_sku_performance(self, top_n=15, filename='top_skus.png'):
        """Plot top performing SKUs"""
        top_skus = self.df.groupby('sku')['total_amount'].sum().nlargest(top_n)
        
        fig, ax = plt.subplots(figsize=(12, 8))
        colors = plt.cm.viridis(np.linspace(0, 1, len(top_skus)))
        bars = ax.barh(range(len(top_skus)), top_skus.values, color=colors, edgecolor='black', linewidth=1.5)
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax.text(width, bar.get_y() + bar.get_height()/2.,
                   f' ${width:,.0f}',
                   ha='left', va='center', fontsize=9, fontweight='bold')
        
        ax.set_yticks(range(len(top_skus)))
        ax.set_yticklabels([f'SKU {sku}' for sku in top_skus.index])
        ax.set_title(f'Top {top_n} SKUs by Revenue', fontsize=16, fontweight='bold')
        ax.set_xlabel('Revenue ($)', fontsize=12)
        plt.tight_layout()
        
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_monthly_seasonality(self, filename='monthly_seasonality.png'):
        """Plot monthly seasonality pattern"""
        monthly_data = self.df.groupby('month').agg({
            'total_amount': 'sum',
            'transaction_id': 'count'
        })
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
        
        # Revenue by month
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        ax1.plot(monthly_data.index, monthly_data['total_amount'], marker='o', linewidth=2.5, 
                markersize=8, color='#2E86AB')
        ax1.fill_between(monthly_data.index, monthly_data['total_amount'], alpha=0.3, color='#2E86AB')
        ax1.set_title('Monthly Revenue Pattern (Seasonality)', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Revenue ($)', fontsize=11)
        ax1.set_xticks(range(1, 13))
        ax1.set_xticklabels(months, rotation=45)
        ax1.grid(True, alpha=0.3)
        
        # Transactions by month
        ax2.bar(monthly_data.index, monthly_data['transaction_id'], color='#A23B72', 
               alpha=0.7, edgecolor='black', linewidth=1.5)
        ax2.set_title('Monthly Transaction Count', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Month', fontsize=11)
        ax2.set_ylabel('Transactions', fontsize=11)
        ax2.set_xticks(range(1, 13))
        ax2.set_xticklabels(months, rotation=45)
        ax2.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_customer_segmentation(self, filename='customer_segments.png'):
        """Plot customer lifetime value segments"""
        customer_ltv = self.df.groupby('customer_id')['total_amount'].sum()
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Create segments
        segments = pd.qcut(customer_ltv, q=5, labels=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        segment_counts = segments.value_counts().sort_index()
        
        colors = ['#d62728', '#ff7f0e', '#2ca02c', '#1f77b4', '#9467bd']
        wedges, texts, autotexts = ax.pie(segment_counts.values, labels=segment_counts.index, 
                                          autopct='%1.1f%%', colors=colors, startangle=90,
                                          textprops={'fontsize': 11, 'fontweight': 'bold'})
        
        ax.set_title('Customer Segmentation by Lifetime Value', fontsize=16, fontweight='bold')
        plt.tight_layout()
        
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_return_analysis(self, filename='return_analysis.png'):
        """Plot return rates by category"""
        returns_by_category = self.df.groupby('category').agg({
            'returned': 'sum',
            'transaction_id': 'count'
        })
        returns_by_category['return_rate'] = (returns_by_category['returned'] / 
                                              returns_by_category['transaction_id'] * 100)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = plt.cm.RdYlGn_r(np.linspace(0.3, 0.7, len(returns_by_category)))
        bars = ax.bar(returns_by_category.index, returns_by_category['return_rate'], 
                     color=colors, edgecolor='black', linewidth=1.5)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}%',
                   ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax.set_title('Return Rates by Product Category', fontsize=16, fontweight='bold')
        ax.set_xlabel('Category', fontsize=12)
        ax.set_ylabel('Return Rate (%)', fontsize=12)
        ax.set_ylim(0, returns_by_category['return_rate'].max() * 1.15)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_payment_method_distribution(self, filename='payment_methods.png'):
        """Plot payment method usage"""
        payment_data = self.df.groupby('payment_method').agg({
            'transaction_id': 'count',
            'total_amount': 'sum'
        })
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Transaction count
        colors = plt.cm.Set3(np.linspace(0, 1, len(payment_data)))
        ax1.pie(payment_data['transaction_id'], labels=payment_data.index, autopct='%1.1f%%',
               colors=colors, startangle=90)
        ax1.set_title('Transactions by Payment Method', fontsize=14, fontweight='bold')
        
        # Revenue
        ax2.pie(payment_data['total_amount'], labels=payment_data.index, autopct='%1.1f%%',
               colors=colors, startangle=90)
        ax2.set_title('Revenue by Payment Method', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_order_value_distribution(self, filename='order_distribution.png'):
        """Plot distribution of order values"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.hist(self.df['total_amount'], bins=50, color='#2E86AB', alpha=0.7, edgecolor='black', linewidth=1.5)
        ax.axvline(self.df['total_amount'].mean(), color='red', linestyle='--', linewidth=2, label=f"Mean: ${self.df['total_amount'].mean():.2f}")
        ax.axvline(self.df['total_amount'].median(), color='green', linestyle='--', linewidth=2, label=f"Median: ${self.df['total_amount'].median():.2f}")
        
        ax.set_title('Distribution of Order Values', fontsize=16, fontweight='bold')
        ax.set_xlabel('Order Value ($)', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.legend(fontsize=10)
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_day_of_week_pattern(self, filename='day_of_week.png'):
        """Plot sales pattern by day of week"""
        dow_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        dow_data = self.df.groupby('day_of_week')['total_amount'].agg(['sum', 'count'])
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        # Revenue by day
        colors_gradient = plt.cm.Blues(np.linspace(0.4, 0.8, len(dow_data)))
        ax1.bar(range(len(dow_data)), dow_data['sum'], color=colors_gradient, edgecolor='black', linewidth=1.5)
        ax1.set_xticks(range(len(dow_data)))
        ax1.set_xticklabels(dow_names, rotation=45, ha='right')
        ax1.set_title('Revenue by Day of Week', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Revenue ($)', fontsize=11)
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Transactions by day
        ax2.bar(range(len(dow_data)), dow_data['count'], color=colors_gradient, edgecolor='black', linewidth=1.5)
        ax2.set_xticks(range(len(dow_data)))
        ax2.set_xticklabels(dow_names, rotation=45, ha='right')
        ax2.set_title('Transactions by Day of Week', fontsize=14, fontweight='bold')
        ax2.set_ylabel('Transaction Count', fontsize=11)
        ax2.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def create_dashboard(self):
        """Create comprehensive visualization dashboard"""
        print("Generating visualizations...")
        self.plot_revenue_trend()
        self.plot_category_distribution()
        self.plot_top_sku_performance()
        self.plot_monthly_seasonality()
        self.plot_customer_segmentation()
        self.plot_return_analysis()
        self.plot_payment_method_distribution()
        self.plot_order_value_distribution()
        self.plot_day_of_week_pattern()
        print("All visualizations saved successfully!")
