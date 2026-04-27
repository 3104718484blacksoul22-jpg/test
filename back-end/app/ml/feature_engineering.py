import pandas as pd
import numpy as np
import holidays
from datetime import datetime


class FeatureEngineer:
    """特征工程类"""
    
    def __init__(self):
        # 加载节假日数据
        self.us_holidays = holidays.US()
    
    def add_time_features(self, df: pd.DataFrame, timestamp_col: str = 'timestamp') -> pd.DataFrame:
        """添加时间特征"""
        # 确保 timestamp 列是 datetime 类型
        df[timestamp_col] = pd.to_datetime(df[timestamp_col])
        
        # 提取时间特征
        df['year'] = df[timestamp_col].dt.year
        df['month'] = df[timestamp_col].dt.month
        df['day'] = df[timestamp_col].dt.day
        df['hour'] = df[timestamp_col].dt.hour
        df['weekday'] = df[timestamp_col].dt.weekday
        
        # 添加周末特征
        df['is_weekend'] = df['weekday'].apply(lambda x: 1 if x >= 5 else 0)
        
        # 添加节假日特征
        df['is_holiday'] = df[timestamp_col].apply(lambda x: 1 if x in self.us_holidays else 0)
        
        # 添加季节特征
        df['season'] = df['month'].apply(self._get_season)
        
        return df
    
    def _get_season(self, month: int) -> int:
        """获取季节"""
        if month in [3, 4, 5]:
            return 0  # 春季
        elif month in [6, 7, 8]:
            return 1  # 夏季
        elif month in [9, 10, 11]:
            return 2  # 秋季
        else:
            return 3  # 冬季
    
    def add_lag_features(self, df: pd.DataFrame, target_col: str, lags: list) -> pd.DataFrame:
        """添加滞后特征"""
        for lag in lags:
            df[f'{target_col}_lag_{lag}'] = df[target_col].shift(lag)
        return df
    
    def add_rolling_features(self, df: pd.DataFrame, target_col: str, windows: list) -> pd.DataFrame:
        """添加滚动统计特征"""
        for window in windows:
            df[f'{target_col}_rolling_mean_{window}'] = df[target_col].rolling(window=window).mean()
            df[f'{target_col}_rolling_std_{window}'] = df[target_col].rolling(window=window).std()
        return df
    
    def engineer_features(self, df: pd.DataFrame, timestamp_col: str = 'timestamp', target_col: str = 'power_value') -> pd.DataFrame:
        """完整的特征工程流程"""
        # 添加时间特征
        df = self.add_time_features(df, timestamp_col)
        
        # 添加滞后特征
        df = self.add_lag_features(df, target_col, [1, 24, 48])
        
        # 添加滚动特征
        df = self.add_rolling_features(df, target_col, [24, 48, 72])
        
        # 填充缺失值
        df = df.fillna(df.mean())
        
        return df
