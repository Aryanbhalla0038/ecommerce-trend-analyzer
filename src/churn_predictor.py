"""
Customer Churn Predictor Module
Identifies and predicts customer churn indicators
"""

import pandas as pd
import numpy as np
from datetime import timedelta


class ChurnPredictor:
    """Predict and analyze customer churn"""
    
    def __init__(self, df):
        """
        Initialize predictor with dataframe
        
        Parameters:
        -----------
        df : pd.DataFrame
            Transaction data
        """
        self.df = df.copy()
        self.max_date = self.df['date'].max()
    
    def identify_at_risk_customers(self, days_inactive=90, min_historically_spent=50):
        """
        Identify customers at risk of churn
        
        Parameters:
        -----------
        days_inactive : int
            Days without purchase to consider at risk
        min_historically_spent : float
            Minimum historical spending to include
            
        Returns:
        --------
        dict
            At-risk customer metrics
        """
        customer_activity = self.df.groupby('customer_id').agg({
            'date': 'max',
            'total_amount': ['sum', 'count', 'mean'],
            'returned': 'sum'
        })
        
        customer_activity.columns = ['last_purchase', 'total_spent', 'purchase_count', 'avg_order_value', 'returns']
        
        # Filter by minimum spending
        customer_activity = customer_activity[customer_activity['total_spent'] >= min_historically_spent]
        
        # Calculate days since last purchase
        customer_activity['days_since_purchase'] = (self.max_date - customer_activity['last_purchase']).dt.days
        
        # Identify at-risk customers
        at_risk = customer_activity[customer_activity['days_since_purchase'] >= days_inactive]
        
        return {
            'total_at_risk_customers': len(at_risk),
            'at_risk_percentage': round(len(at_risk) / len(customer_activity) * 100, 2),
            'avg_ltv_at_risk': at_risk['total_spent'].mean(),
            'at_risk_customers': at_risk.to_dict()
        }
    
    def calculate_churn_rate(self, current_period_days=30, previous_period_days=30):
        """
        Calculate customer churn rate
        
        Parameters:
        -----------
        current_period_days : int
            Days in current period
        previous_period_days : int
            Days in previous period
            
        Returns:
        --------
        dict
            Churn rate metrics
        """
        current_start = self.max_date - timedelta(days=current_period_days)
        previous_start = self.max_date - timedelta(days=current_period_days + previous_period_days)
        previous_end = self.max_date - timedelta(days=current_period_days)
        
        # Customers in previous period
        prev_customers = set(self.df[
            (self.df['date'] >= previous_start) & (self.df['date'] <= previous_end)
        ]['customer_id'].unique())
        
        # Customers in current period
        curr_customers = set(self.df[
            self.df['date'] >= current_start
        ]['customer_id'].unique())
        
        # Churned customers
        churned = prev_customers - curr_customers
        churn_rate = len(churned) / len(prev_customers) * 100 if len(prev_customers) > 0 else 0
        
        return {
            'churned_customers': len(churned),
            'customers_in_previous_period': len(prev_customers),
            'churn_rate_%': round(churn_rate, 2),
            'customers_retained': len(prev_customers - churned)
        }
    
    def analyze_churn_predictors(self):
        """
        Analyze factors that predict churn
        
        Returns:
        --------
        dict
            Churn predictor analysis
        """
        customer_data = self.df.groupby('customer_id').agg({
            'date': ['max', 'min', 'count'],
            'total_amount': ['sum', 'mean', 'std'],
            'returned': 'sum',
            'refunded': 'sum',
            'category': lambda x: x.nunique()
        })
        
        customer_data.columns = ['last_purchase', 'first_purchase', 'purchase_frequency', 'total_spent', 'avg_order', 'spending_variance', 'returns', 'refunds', 'category_diversity']
        
        customer_data['account_age_days'] = (customer_data['last_purchase'] - customer_data['first_purchase']).dt.days
        customer_data['days_since_last_purchase'] = (self.max_date - customer_data['last_purchase']).dt.days
        customer_data['return_rate'] = customer_data['returns'] / customer_data['purchase_frequency']
        customer_data['refund_rate'] = customer_data['refunds'] / customer_data['purchase_frequency']
        
        # Identify churn threshold (customers inactive for 90+ days)
        customer_data['is_churned'] = customer_data['days_since_last_purchase'] >= 90
        
        churned_stats = {
            'avg_purchase_frequency_churned': customer_data[customer_data['is_churned']]['purchase_frequency'].mean(),
            'avg_purchase_frequency_active': customer_data[~customer_data['is_churned']]['purchase_frequency'].mean(),
            'avg_ltv_churned': customer_data[customer_data['is_churned']]['total_spent'].mean(),
            'avg_ltv_active': customer_data[~customer_data['is_churned']]['total_spent'].mean(),
            'avg_return_rate_churned': customer_data[customer_data['is_churned']]['return_rate'].mean(),
            'avg_return_rate_active': customer_data[~customer_data['is_churned']]['return_rate'].mean()
        }
        
        return churned_stats
    
    def segment_by_churn_risk(self):
        """
        Segment customers by churn risk level
        
        Returns:
        --------
        dict
            Customer churn risk segments
        """
        customer_data = self.df.groupby('customer_id').agg({
            'date': 'max',
            'total_amount': ['sum', 'count'],
            'returned': 'sum'
        })
        
        customer_data.columns = ['last_purchase', 'total_spent', 'purchase_count', 'returns']
        customer_data['days_inactive'] = (self.max_date - customer_data['last_purchase']).dt.days
        customer_data['return_rate'] = customer_data['returns'] / customer_data['purchase_count']
        
        # Risk scoring
        def calculate_risk_score(row):
            score = 0
            # Inactivity factor (0-40 points)
            if row['days_inactive'] >= 90:
                score += 40
            elif row['days_inactive'] >= 60:
                score += 30
            elif row['days_inactive'] >= 30:
                score += 15
            
            # Low spending factor (0-30 points)
            if row['total_spent'] < 50:
                score += 30
            elif row['total_spent'] < 150:
                score += 15
            
            # High return rate factor (0-30 points)
            if row['return_rate'] > 0.2:
                score += 30
            elif row['return_rate'] > 0.1:
                score += 15
            
            return score
        
        customer_data['risk_score'] = customer_data.apply(calculate_risk_score, axis=1)
        
        def assign_risk_level(score):
            if score >= 70:
                return 'High'
            elif score >= 40:
                return 'Medium'
            else:
                return 'Low'
        
        customer_data['risk_level'] = customer_data['risk_score'].apply(assign_risk_level)
        
        risk_distribution = customer_data['risk_level'].value_counts().to_dict()
        
        return {
            'risk_distribution': risk_distribution,
            'high_risk_count': risk_distribution.get('High', 0),
            'high_risk_percentage': round(risk_distribution.get('High', 0) / len(customer_data) * 100, 2),
            'avg_ltv_high_risk': customer_data[customer_data['risk_level'] == 'High']['total_spent'].mean()
        }
    
    def predict_ltv_churn_correlation(self):
        """
        Analyze correlation between LTV and churn
        
        Returns:
        --------
        dict
            LTV-Churn correlation analysis
        """
        customer_data = self.df.groupby('customer_id').agg({
            'date': 'max',
            'total_amount': 'sum',
            'transaction_id': 'count'
        })
        
        customer_data.columns = ['last_purchase', 'ltv', 'transactions']
        customer_data['days_inactive'] = (self.max_date - customer_data['last_purchase']).dt.days
        customer_data['is_active'] = customer_data['days_inactive'] < 90
        
        # Correlation
        correlation = customer_data[['ltv', 'days_inactive']].corr().iloc[0, 1]
        
        return {
            'ltv_churn_correlation': round(correlation, 4),
            'interpretation': 'Customers with higher LTV are more likely to become inactive' if correlation > 0 else 'Customers with higher LTV are less likely to churn'
        }
    
    def get_churn_summary(self):
        """Get comprehensive churn analysis summary"""
        return {
            'at_risk_customers': self.identify_at_risk_customers(),
            'churn_rate': self.calculate_churn_rate(),
            'churn_predictors': self.analyze_churn_predictors(),
            'risk_segments': self.segment_by_churn_risk(),
            'ltv_correlation': self.predict_ltv_churn_correlation()
        }
