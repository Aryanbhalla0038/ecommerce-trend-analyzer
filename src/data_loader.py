"""
Data Loader Module
Loads and preprocesses e-commerce transaction data
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os


class DataLoader:
    """Load and preprocess e-commerce transaction data"""
    
    def __init__(self, data_path=None):
        self.data_path = data_path
        self.df = None
    
    def generate_sample_data(self, n_records=500000, seed=42):
        """
        Generate sample e-commerce transaction data
        
        Parameters:
        -----------
        n_records : int
            Number of transaction records to generate
        seed : int
            Random seed for reproducibility
            
        Returns:
        --------
        pd.DataFrame
            Generated transaction data
        """
        np.random.seed(seed)
        
        start_date = datetime(2023, 1, 1)
        dates = [start_date + timedelta(days=int(x)) for x in np.random.exponential(100, n_records)]
        
        # Generate products
        product_ids = np.random.choice(range(1000, 2500), n_records)
        categories = np.random.choice(['Electronics', 'Clothing', 'Home', 'Books', 'Sports'], n_records)
        skus = np.random.choice(range(5000, 10000), n_records)
        
        # Generate customer data
        customer_ids = np.random.choice(range(10000, 15000), n_records)
        
        # Generate transaction details
        quantities = np.random.poisson(2, n_records) + 1
        prices = np.random.exponential(50, n_records) + 5
        
        # Add seasonality to prices
        months = np.array([d.month for d in dates])
        seasonal_factor = 1 + 0.3 * np.sin(2 * np.pi * (months - 1) / 12)
        prices = prices * seasonal_factor
        
        # Calculate total
        totals = quantities * prices
        
        # Generate shipping and payment info
        shipping_times = np.random.poisson(3, n_records) + 1
        payment_methods = np.random.choice(['Credit Card', 'Debit Card', 'PayPal', 'COD'], n_records)
        is_paid = np.random.choice([True, False], n_records, p=[0.95, 0.05])
        
        # Add churn indicators (returns, complaints, refunds)
        return_rate = np.random.random(n_records)
        returns = return_rate < 0.1  # 10% return rate
        refunds = returns & (np.random.random(n_records) > 0.3)
        
        data = {
            'transaction_id': range(1, n_records + 1),
            'date': dates,
            'customer_id': customer_ids,
            'product_id': product_ids,
            'sku': skus,
            'category': categories,
            'quantity': quantities,
            'unit_price': prices,
            'total_amount': totals,
            'payment_method': payment_methods,
            'is_paid': is_paid,
            'shipping_time_days': shipping_times,
            'returned': returns,
            'refunded': refunds
        }
        
        self.df = pd.DataFrame(data)
        self._preprocess_data()
        
        return self.df
    
    def load_from_csv(self, filepath):
        """
        Load data from CSV file
        
        Parameters:
        -----------
        filepath : str
            Path to CSV file
            
        Returns:
        --------
        pd.DataFrame
            Loaded transaction data
        """
        self.df = pd.read_csv(filepath)
        self._preprocess_data()
        return self.df
    
    def _preprocess_data(self):
        """Preprocess loaded data"""
        if self.df is None:
            return
        
        # Convert date column to datetime
        if 'date' in self.df.columns:
            self.df['date'] = pd.to_datetime(self.df['date'])
        
        # Remove duplicates
        self.df = self.df.drop_duplicates()
        
        # Handle missing values
        self.df = self.df.fillna(method='ffill')
        
        # Create additional features
        self.df['month'] = self.df['date'].dt.month
        self.df['quarter'] = self.df['date'].dt.quarter
        self.df['year'] = self.df['date'].dt.year
        self.df['day_of_week'] = self.df['date'].dt.dayofweek
        self.df['week'] = self.df['date'].dt.isocalendar().week
    
    def get_data(self):
        """Return loaded and preprocessed data"""
        return self.df
    
    def save_to_csv(self, output_path):
        """
        Save data to CSV file
        
        Parameters:
        -----------
        output_path : str
            Output file path
        """
        if self.df is not None:
            self.df.to_csv(output_path, index=False)
            print(f"Data saved to {output_path}")
    
    def get_data_summary(self):
        """Get summary statistics of loaded data"""
        return {
            'total_records': len(self.df),
            'date_range': (self.df['date'].min(), self.df['date'].max()),
            'unique_customers': self.df['customer_id'].nunique(),
            'unique_products': self.df['product_id'].nunique(),
            'total_revenue': self.df['total_amount'].sum(),
            'average_order_value': self.df['total_amount'].mean()
        }
