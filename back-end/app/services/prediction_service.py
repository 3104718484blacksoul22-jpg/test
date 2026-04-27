from datetime import datetime, timedelta
from typing import Tuple, Optional
import pandas as pd
import numpy as np

from app.services.model_service import ModelService
from app.ml.preprocessing import DataPreprocessor
from app.ml.feature_engineering import FeatureEngineer


class PredictionService:
    """预测服务类"""
    
    def __init__(self):
        self.model_service = ModelService()
        self.preprocessor = DataPreprocessor()
        self.feature_engineer = FeatureEngineer()
    
    async def predict(
        self,
        user_id: int,
        prediction_date: datetime,
        prediction_type: str
    ) -> Tuple[float, float]:
        """生成能耗预测"""
        # 获取当前活跃的模型
        model_name = self.model_service.get_active_model()
        
        # 加载模型
        model = self.model_service.load_model(model_name)
        
        # 准备特征数据
        features = self._prepare_features(prediction_date, prediction_type)
        
        # 进行预测
        predicted_value = model.predict([features])[0]
        
        # 计算置信度（这里简化处理）
        confidence = 0.85 + np.random.uniform(-0.05, 0.05)
        confidence = max(0.7, min(0.95, confidence))
        
        return predicted_value, confidence
    
    def _prepare_features(self, prediction_date: datetime, prediction_type: str) -> list:
        """准备特征数据"""
        # 提取日期特征
        year = prediction_date.year
        month = prediction_date.month
        day = prediction_date.day
        hour = prediction_date.hour
        weekday = prediction_date.weekday()
        
        # 生成时间特征
        is_weekend = 1 if weekday >= 5 else 0
        is_holiday = self._is_holiday(prediction_date)
        
        # 生成季节特征
        season = self._get_season(month)
        
        # 生成其他特征
        # 这里可以根据实际需求添加更多特征
        
        # 返回特征列表
        return [
            year, month, day, hour, weekday,
            is_weekend, is_holiday,
            season
        ]
    
    def _is_holiday(self, date: datetime) -> int:
        """判断是否为节假日"""
        # 这里可以使用holidays库来判断
        # 简化处理，返回0
        return 0
    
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
    
    def get_energy_saving_tips(self, predicted_value: float) -> str:
        """根据预测值生成节能建议"""
        if predicted_value > 10:
            return "能耗较高，建议减少大功率电器的使用时间，关闭不必要的电器。"
        elif predicted_value > 5:
            return "能耗适中，建议继续保持良好的用电习惯。"
        else:
            return "能耗较低，继续保持节能好习惯！"
