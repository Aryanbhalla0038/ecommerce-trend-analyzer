"""
Exploratory Data Analysis Module
Comprehensive EDA for e-commerce transaction data
"""

import pandas as pd
import numpy as np
from scipy import stats


class EDAAnalyzer:
    """Perform exploratory data analysis on e-commerce data"""
    
    def __init__(self, df):
        """
        Initialize analyzer with dataframe
        
        Parameters:
        -----------
        df : pd.DataFrame
            Transaction data
        """
        self.df = df.copy()
    
    def get_basic_statistics(self):
        """Get basic statistical summary"""
        return {
            'total_transactions': len(self.df),
            'date_range': {
                'start': str(self.df['date'].min()),
                'end': str(self.df['date'].max()),
                'duration_days': (self.df['date'].max() - self.df['date'].min()).days
            },
            'numeric_summary': self.df.describe().to_dict()
        }
    
    def analyze_revenue(self):
        """Analyze revenue patterns"""
        return {
            'total_revenue': self.df['total_amount'].sum(),
            'average_order_value': self.df['total_amount'].mean(),
            'median_order_value': self.df['total_amount'].median(),
            'std_deviation': self.df['total_amount'].std(),
            'min_order': self.df['total_amount'].min(),
            'max_order': self.df['total_amount'].max(),
            'revenue_by_category': self.df.groupby('category')['total_amount'].sum().to_dict(),
            'average_order_by_category': self.df.groupby('category')['total_amount'].mean().to_dict()
        }
    
    def analyze_customer_behavior(self):
        """Analyze customer behavior patterns"""
        customer_stats = self.df.groupby('customer_id').agg({
            'transaction_id': 'count',
            'total_amount': ['sum', 'mean'],
            'returned': 'sum',
            'refunded': 'sum'
        }).round(2)
        
        customer_stats.columns = ['total_purchases', 'total_spent', 'avg_order_value', 'total_returns', 'total_refunds']
        
        return {
            'total_customers': self.df['customer_id'].nunique(),
            'avg_purchases_per_customer': customer_stats['total_purchases'].mean(),
            'avg_customer_lifetime_value': customer_stats['total_spent'].mean(),
            'customer_purchase_distribution': customer_stats['total_purchases'].describe().to_dict(),
            'high_value_customers': customer_stats.nlargest(10, 'total_spent')[['total_spent', 'total_purchases']].to_dict()
        }
    
    def identify_seasonal_trends(self):
        """Identify seasonal demand patterns"""
        # Monthly analysis
        monthly_data = self.df.groupby('month').agg({
            'transaction_id': 'count',
            'total_amount': 'sum',
            'quantity': 'sum'
        }).round(2)
        
        monthly_data.columns = ['total_transactions', 'total_revenue', 'total_quantity']
        
        # Quarterly analysis
        quarterly_data = self.df.groupby('quarter').agg({
            'transaction_id': 'count',
            'total_amount': 'sum'
        }).round(2)
        
        quarterly_data.columns = ['total_transactions', 'total_revenue']
        
        # Day of week analysis
        dow_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        dow_data = self.df.groupby('day_of_week')['total_amount'].agg(['sum', 'mean', 'count']).round(2)
        dow_data.index = dow_names
        dow_data.columns = ['total_revenue', 'avg_transaction', 'transaction_count']
        
        return {
            'monthly_trends': monthly_data.to_dict(),
            'quarterly_trends': quarterly_data.to_dict(),
            'day_of_week_trends': dow_data.to_dict(),
            'peak_month': monthly_data['total_revenue'].idxmax(),
            'peak_quarter': quarterly_data['total_revenue'].idxmax()
        }
    
    def analyze_top_performers(self, top_n=20):
        """Identify top-performing SKUs and products"""
        # Top SKUs
        top_skus = self.df.groupby('sku').agg({
            'transaction_id': 'count',
            'total_amount': 'sum',
            'quantity': 'sum'
        }).sort_values('total_amount', ascending=False).head(top_n)
        
        top_skus.columns = ['transactions', 'revenue', 'quantity_sold']
        
        # Top products
        top_products = self.df.groupby('product_id').agg({
            'transaction_id': 'count',
            'total_amount': 'sum',
            'category': lambda x: x.mode()[0]
        }).sort_values('total_amount', ascending=False).head(top_n)
        
        top_products.columns = ['transactions', 'revenue', 'category']
        
        # Top categories
        top_categories = self.df.groupby('category').agg({
            'transaction_id': 'count',
            'total_amount': 'sum',
            'quantity': 'sum'
        }).sort_values('total_amount', ascending=False)
        
        top_categories.columns = ['transactions', 'revenue', 'quantity_sold']
        
        return {
            'top_skus': top_skus.to_dict(),
            'top_products': top_products.to_dict(),
            'top_categories': top_categories.to_dict()
        }
    
    def analyze_payment_patterns(self):
        """Analyze payment method trends"""
        payment_analysis = self.df.groupby('payment_method').agg({
            'transaction_id': 'count',
            'total_amount': 'sum',
            'is_paid': 'sum'
        }).round(2)
        
        payment_analysis.columns = ['total_transactions', 'revenue', 'successful_payments']
        payment_analysis['success_rate'] = (payment_analysis['successful_payments'] / payment_analysis['total_transactions'] * 100).round(2)
        
        return payment_analysis.to_dict()
    
    def analyze_returns_and_refunds(self):
        """Analyze return and refund patterns"""
        total_transactions = len(self.df)
        total_returns = self.df['returned'].sum()
        total_refunds = self.df['refunded'].sum()
        
        return_rate = (total_returns / total_transactions * 100)
        refund_rate = (total_refunds / total_transactions * 100)
        
        # By category
        returns_by_category = self.df.groupby('category').agg({
            'returned': ['sum', 'count']
        }).round(2)
        
        returns_by_category.columns = ['returns', 'transactions']
        returns_by_category['return_rate_%'] = (returns_by_category['returns'] / returns_by_category['transactions'] * 100).round(2)
        
        # By payment method
        returns_by_payment = self.df.groupby('payment_method').agg({
            'returned': ['sum', 'count']
        }).round(2)
        
        returns_by_payment.columns = ['returns', 'transactions']
        returns_by_payment['return_rate_%'] = (returns_by_payment['returns'] / returns_by_payment['transactions'] * 100).round(2)
        
        return {
            'total_return_rate_%': round(return_rate, 2),
            'total_refund_rate_%': round(refund_rate, 2),
            'returns_by_category': returns_by_category.to_dict(),
            'returns_by_payment_method': returns_by_payment.to_dict()
        }
    
    def analyze_shipping_efficiency(self):
        """Analyze shipping time patterns"""
        shipping_stats = {
            'avg_shipping_time': self.df['shipping_time_days'].mean(),
            'median_shipping_time': self.df['shipping_time_days'].median(),
            'max_shipping_time': self.df['shipping_time_days'].max(),
            'shipping_by_category': self.df.groupby('category')['shipping_time_days'].mean().to_dict()
        }
        
        return shipping_stats
    
    def get_correlation_analysis(self):
        """Analyze correlations between numeric features"""
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        correlation_matrix = self.df[numeric_cols].corr()
        
        return correlation_matrix.to_dict()
    
    def identify_outliers(self, column='total_amount', threshold=3):
        """Identify outliers using z-score"""
        z_scores = np.abs(stats.zscore(self.df[column].dropna()))
        outliers = (z_scores > threshold).sum()
        
        return {
            'column': column,
            'outlier_count': int(outliers),
            'outlier_percentage': round(outliers / len(self.df) * 100, 2),
            'threshold': threshold
        }
    
    def get_comprehensive_report(self):
        """Generate comprehensive EDA report"""
        report = {
            'basic_statistics': self.get_basic_statistics(),
            'revenue_analysis': self.analyze_revenue(),
            'customer_behavior': self.analyze_customer_behavior(),
            'seasonal_trends': self.identify_seasonal_trends(),
            'top_performers': self.analyze_top_performers(),
            'payment_patterns': self.analyze_payment_patterns(),
            'returns_refunds': self.analyze_returns_and_refunds(),
            'shipping_efficiency': self.analyze_shipping_efficiency(),
            'outliers': self.identify_outliers()
        }
        
        return report
