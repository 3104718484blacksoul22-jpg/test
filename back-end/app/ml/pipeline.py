import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV

from app.ml.preprocessing import DataPreprocessor
from app.ml.feature_engineering import FeatureEngineer
from app.ml.trainers import XGBoostTrainer, LightGBMTrainer, TensorFlowTrainer
from app.ml.config import ml_config


class MLPipeline:
    """机器学习流水线类"""
    
    def __init__(self, model_type=ml_config.DEFAULT_MODEL_TYPE):
        self.model_type = model_type
        self.preprocessor = DataPreprocessor()
        self.feature_engineer = FeatureEngineer()
        self.trainer = self._get_trainer()
        self.model = None
    
    def _get_trainer(self):
        """获取训练器"""
        if self.model_type == "XGBoost":
            return XGBoostTrainer()
        elif self.model_type == "LightGBM":
            return LightGBMTrainer()
        elif self.model_type == "TensorFlow":
            return TensorFlowTrainer()
        else:
            raise ValueError(f"Unsupported model type: {self.model_type}")
    
    def train(self, data_path: str, params: dict = None):
        """训练模型"""
        self.model = self.trainer.train(data_path, params)
        return self.model
    
    def predict(self, X):
        """进行预测"""
        if self.model is None:
            raise ValueError("Model not trained")
        
        # 处理输入数据
        if isinstance(X, dict):
            X = pd.DataFrame([X])
        elif isinstance(X, list):
            if isinstance(X[0], dict):
                X = pd.DataFrame(X)
            else:
                X = pd.DataFrame([X], columns=ml_config.FEATURES)
        
        # 预处理数据
        X_processed = self.preprocessor.transform(X)
        
        # 进行预测
        return self.model.predict(X_processed)
    
    def grid_search(self, data_path: str, param_grid: dict, cv: int = 5):
        """网格搜索调参"""
        # 加载和预处理数据
        X_train, X_test, y_train, y_test = self.trainer.load_and_preprocess_data(data_path)
        
        # 创建模型
        if self.model_type == "XGBoost":
            model = XGBoostTrainer().model
        elif self.model_type == "LightGBM":
            model = LightGBMTrainer().model
        else:
            raise ValueError(f"Grid search not supported for {self.model_type}")
        
        # 网格搜索
        grid_search = GridSearchCV(
            estimator=model,
            param_grid=param_grid,
            cv=cv,
            scoring='r2',
            n_jobs=-1
        )
        
        grid_search.fit(X_train, y_train)
        
        # 更新模型为最佳模型
        self.model = grid_search.best_estimator_
        
        print(f"Best Parameters: {grid_search.best_params_}")
        print(f"Best Score: {grid_search.best_score_}")
        
        return self.model
    
    def save_model(self, model_path: str):
        """保存模型"""
        import joblib
        joblib.dump(self.model, model_path)
    
    def load_model(self, model_path: str):
        """加载模型"""
        import joblib
        self.model = joblib.load(model_path)
