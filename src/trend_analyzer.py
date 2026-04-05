"""
Trend Analyzer Module
Identifies trends and patterns in e-commerce data
"""

import pandas as pd
import numpy as np
from scipy import stats


class TrendAnalyzer:
    """Analyze trends in e-commerce data"""
    
    def __init__(self, df):
        """
        Initialize analyzer with dataframe
        
        Parameters:
        -----------
        df : pd.DataFrame
            Transaction data
        """
        self.df = df.copy()
    
    def calculate_growth_rate(self, period='monthly'):
        """
        Calculate growth rate over time
        
        Parameters:
        -----------
        period : str
            'daily', 'monthly', or 'quarterly'
            
        Returns:
        --------
        dict
            Growth rate metrics
        """
        if period == 'daily':
            grouped = self.df.groupby(self.df['date'].dt.date)['total_amount'].sum()
        elif period == 'monthly':
            grouped = self.df.groupby(self.df['date'].dt.to_period('M'))['total_amount'].sum()
        else:  # quarterly
            grouped = self.df.groupby(self.df['date'].dt.to_period('Q'))['total_amount'].sum()
        
        growth_rates = grouped.pct_change() * 100
        
        return {
            'average_growth': growth_rates.mean(),
            'max_growth': growth_rates.max(),
            'min_growth': growth_rates.min(),
            'current_trend': 'increasing' if growth_rates.iloc[-1] > 0 else 'decreasing',
            'volatility': growth_rates.std()
        }
    
    def identify_anomalies(self, column='total_amount', window=30, threshold=2):
        """
        Identify anomalies using moving average
        
        Parameters:
        -----------
        column : str
            Column to analyze
        window : int
            Moving average window
        threshold : float
            Standard deviation threshold
            
        Returns:
        --------
        dict
            Anomaly information
        """
        daily_data = self.df.groupby(self.df['date'].dt.date)[column].sum()
        
        moving_mean = daily_data.rolling(window=window).mean()
        moving_std = daily_data.rolling(window=window).std()
        
        upper_bound = moving_mean + (threshold * moving_std)
        lower_bound = moving_mean - (threshold * moving_std)
        
        anomalies = (daily_data > upper_bound) | (daily_data < lower_bound)
        
        return {
            'total_anomalies': anomalies.sum(),
            'anomaly_percentage': round(anomalies.sum() / len(daily_data) * 100, 2),
            'anomaly_dates': daily_data[anomalies].to_dict() if anomalies.sum() > 0 else {}
        }
    
    def predict_trends(self, column='total_amount', periods=30):
        """
        Simple trend prediction using linear regression
        
        Parameters:
        -----------
        column : str
            Column to forecast
        periods : int
            Number of periods to forecast
            
        Returns:
        --------
        dict
            Trend prediction
        """
        daily_data = self.df.groupby(self.df['date'].dt.date)[column].sum()
        
        x = np.arange(len(daily_data))
        y = daily_data.values
        
        # Linear regression
        slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
        
        # Forecast
        future_x = np.arange(len(daily_data), len(daily_data) + periods)
        forecast = slope * future_x + intercept
        
        return {
            'slope': round(slope, 2),
            'intercept': round(intercept, 2),
            'r_squared': round(r_value ** 2, 4),
            'forecast_direction': 'upward' if slope > 0 else 'downward',
            'predicted_values': forecast.tolist()[:10]  # First 10 predictions
        }
    
    def analyze_product_lifecycle(self, top_n=10):
        """
        Analyze product lifecycle stages
        
        Returns:
        --------
        dict
            Product lifecycle analysis
        """
        product_trends = self.df.groupby('product_id').agg({
            'transaction_id': 'count',
            'total_amount': ['sum', 'mean'],
            'date': ['min', 'max']
        })
        
        product_trends.columns = ['purchases', 'revenue', 'avg_price', 'first_sale', 'last_sale']
        product_trends['days_active'] = (product_trends['last_sale'] - product_trends['first_sale']).dt.days
        product_trends['sales_velocity'] = product_trends['purchases'] / (product_trends['days_active'] + 1)
        
        product_trends = product_trends.sort_values('revenue', ascending=False).head(top_n)
        
        return {
            'top_products': product_trends.to_dict(),
            'avg_product_lifecycle_days': self.df.groupby('product_id').apply(
                lambda x: (x['date'].max() - x['date'].min()).days
            ).mean()
        }
    
    def segment_customers_by_value(self):
        """
        Segment customers by their lifetime value
        
        Returns:
        --------
        dict
            Customer segmentation analysis
        """
        customer_value = self.df.groupby('customer_id').agg({
            'total_amount': 'sum',
            'transaction_id': 'count'
        })
        
        customer_value.columns = ['ltv', 'purchase_frequency']
        
        # Quintile segmentation
        customer_value['segment'] = pd.qcut(customer_value['ltv'], q=5, labels=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        
        segment_summary = customer_value.groupby('segment').agg({
            'ltv': ['min', 'max', 'mean'],
            'purchase_frequency': 'mean'
        })
        
        return {
            'customer_segments': segment_summary.to_dict(),
            'segment_distribution': customer_value['segment'].value_counts().to_dict()
        }
    
    def analyze_market_penetration(self):
        """
        Analyze market penetration metrics
        
        Returns:
        --------
        dict
            Market penetration analysis
        """
        total_possible_customers = self.df['customer_id'].max()
        actual_customers = self.df['customer_id'].nunique()
        penetration_rate = (actual_customers / total_possible_customers * 100) if total_possible_customers > 0 else 0
        
        return {
            'total_possible_customers': int(total_possible_customers),
            'actual_customers': actual_customers,
            'penetration_rate_%': round(penetration_rate, 2),
            'new_customers_last_month': len(self.df[self.df['date'] >= self.df['date'].max() - pd.Timedelta(days=30)]['customer_id'].unique())
        }
    
    def analyze_category_trends(self):
        """
        Analyze trends by product category
        
        Returns:
        --------
        dict
            Category trend analysis
        """
        category_trends = self.df.groupby(['month', 'category'])['total_amount'].sum().unstack(fill_value=0)
        
        trend_metrics = {}
        for category in category_trends.columns:
            data = category_trends[category].values
            growth = ((data[-1] - data[0]) / data[0] * 100) if data[0] != 0 else 0
            trend_metrics[category] = {
                'total_revenue': data.sum(),
                'avg_monthly_revenue': data.mean(),
                'growth_%': round(growth, 2),
                'trend': 'growing' if growth > 0 else 'declining'
            }
        
        return trend_metrics
