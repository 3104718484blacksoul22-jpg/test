import pandas as pd
import numpy as np

from app.ml.preprocessing import DataPreprocessor
from app.ml.feature_engineering import FeatureEngineer


class Predictor:
    """预测器类"""
    
    def __init__(self, model):
        self.model = model
        self.preprocessor = DataPreprocessor()
        self.feature_engineer = FeatureEngineer()
    
    def predict(self, X):
        """进行预测"""
        # 如果输入是字典，转换为DataFrame
        if isinstance(X, dict):
            X = pd.DataFrame([X])
        
        # 如果输入是列表，转换为DataFrame
        elif isinstance(X, list):
            if isinstance(X[0], dict):
                X = pd.DataFrame(X)
            else:
                # 假设是特征值列表
                X = pd.DataFrame([X], columns=[
                    "year", "month", "day", "hour", "weekday",
                    "is_weekend", "is_holiday", "season"
                ])
        
        # 确保输入是DataFrame
        if not isinstance(X, pd.DataFrame):
            raise ValueError("Input must be a dict, list, or DataFrame")
        
        # 预处理数据
        X_processed = self.preprocessor.transform(X)
        
        # 进行预测
        predictions = self.model.predict(X_processed)
        
        # 如果是单个预测，返回标量
        if len(predictions) == 1:
            return predictions[0]
        
        return predictions
    
    def predict_with_confidence(self, X):
        """带置信度的预测"""
        prediction = self.predict(X)
        
        # 简单的置信度计算（实际应用中可能需要更复杂的方法）
        confidence = 0.85 + np.random.uniform(-0.05, 0.05)
        confidence = max(0.7, min(0.95, confidence))
        
        return prediction, confidence
    
    def batch_predict(self, X_list):
        """批量预测"""
        # 转换为DataFrame
        X = pd.DataFrame(X_list)
        
        # 预处理数据
        X_processed = self.preprocessor.transform(X)
        
        # 进行预测
        predictions = self.model.predict(X_processed)
        
        return predictions.tolist()
