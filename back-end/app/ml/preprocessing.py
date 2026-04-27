import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from app.ml.config import ml_config


class DataPreprocessor:
    """数据预处理类"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.encoder = OneHotEncoder(handle_unknown='ignore')
        self.preprocessor = None
    
    def fit(self, X: pd.DataFrame):
        """拟合预处理 pipeline"""
        # 创建预处理 pipeline
        numerical_transformer = Pipeline(steps=[
            ('scaler', self.scaler)
        ])
        
        categorical_transformer = Pipeline(steps=[
            ('encoder', self.encoder)
        ])
        
        self.preprocessor = ColumnTransformer(
            transformers=[
                ('num', numerical_transformer, ml_config.NUMERICAL_FEATURES),
                ('cat', categorical_transformer, ml_config.CATEGORICAL_FEATURES)
            ]
        )
        
        self.preprocessor.fit(X)
        return self
    
    def transform(self, X: pd.DataFrame) -> np.ndarray:
        """转换数据"""
        if self.preprocessor is None:
            raise ValueError("Preprocessor not fitted")
        return self.preprocessor.transform(X)
    
    def fit_transform(self, X: pd.DataFrame) -> np.ndarray:
        """拟合并转换数据"""
        return self.fit(X).transform(X)
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """清理数据"""
        # 处理缺失值
        df = df.fillna(df.mean())
        
        # 处理异常值
        for col in ml_config.NUMERICAL_FEATURES:
            if col in df.columns:
                q1 = df[col].quantile(0.25)
                q3 = df[col].quantile(0.75)
                iqr = q3 - q1
                lower_bound = q1 - 1.5 * iqr
                upper_bound = q3 + 1.5 * iqr
                df[col] = df[col].clip(lower_bound, upper_bound)
        
        return df
    
    def load_data(self, file_path: str) -> pd.DataFrame:
        """加载数据"""
        # 支持多种文件格式
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith('.xlsx'):
            df = pd.read_excel(file_path)
        else:
            raise ValueError("Unsupported file format")
        
        return self.clean_data(df)
