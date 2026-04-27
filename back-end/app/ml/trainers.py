import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import xgboost as xgb
import lightgbm as lgb
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout

from app.ml.config import ml_config
from app.ml.preprocessing import DataPreprocessor
from app.ml.feature_engineering import FeatureEngineer


class BaseTrainer:
    """基础训练器类"""
    
    def __init__(self):
        self.preprocessor = DataPreprocessor()
        self.feature_engineer = FeatureEngineer()
        self.model = None
    
    def load_and_preprocess_data(self, data_path: str):
        """加载和预处理数据"""
        # 加载数据
        df = self.preprocessor.load_data(data_path)
        
        # 特征工程
        df = self.feature_engineer.engineer_features(df)
        
        # 分离特征和目标
        X = df[ml_config.FEATURES]
        y = df[ml_config.TARGET]
        
        # 分割数据
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=ml_config.TEST_SIZE, random_state=ml_config.RANDOM_STATE
        )
        
        # 预处理特征
        X_train = self.preprocessor.fit_transform(X_train)
        X_test = self.preprocessor.transform(X_test)
        
        return X_train, X_test, y_train, y_test
    
    def train(self, data_path: str, params: dict):
        """训练模型"""
        raise NotImplementedError("Subclasses must implement train method")
    
    def evaluate(self, X_test, y_test):
        """评估模型"""
        raise NotImplementedError("Subclasses must implement evaluate method")


class XGBoostTrainer(BaseTrainer):
    """XGBoost训练器"""
    
    def train(self, data_path: str, params: dict = None):
        """训练XGBoost模型"""
        # 加载和预处理数据
        X_train, X_test, y_train, y_test = self.load_and_preprocess_data(data_path)
        
        # 使用默认参数或用户提供的参数
        if params is None:
            params = ml_config.XGBOOST_PARAMS
        
        # 创建和训练模型
        self.model = xgb.XGBRegressor(**params, random_state=ml_config.RANDOM_STATE)
        self.model.fit(X_train, y_train)
        
        # 评估模型
        score = self.evaluate(X_test, y_test)
        print(f"XGBoost Model Score: {score}")
        
        return self.model
    
    def evaluate(self, X_test, y_test):
        """评估XGBoost模型"""
        from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
        
        y_pred = self.model.predict(X_test)
        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        
        print(f"R2 Score: {r2}")
        print(f"MAE: {mae}")
        print(f"RMSE: {rmse}")
        
        return r2


class LightGBMTrainer(BaseTrainer):
    """LightGBM训练器"""
    
    def train(self, data_path: str, params: dict = None):
        """训练LightGBM模型"""
        # 加载和预处理数据
        X_train, X_test, y_train, y_test = self.load_and_preprocess_data(data_path)
        
        # 使用默认参数或用户提供的参数
        if params is None:
            params = ml_config.LIGHTGBM_PARAMS
        
        # 创建和训练模型
        self.model = lgb.LGBMRegressor(**params, random_state=ml_config.RANDOM_STATE)
        self.model.fit(X_train, y_train)
        
        # 评估模型
        score = self.evaluate(X_test, y_test)
        print(f"LightGBM Model Score: {score}")
        
        return self.model
    
    def evaluate(self, X_test, y_test):
        """评估LightGBM模型"""
        from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
        
        y_pred = self.model.predict(X_test)
        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        
        print(f"R2 Score: {r2}")
        print(f"MAE: {mae}")
        print(f"RMSE: {rmse}")
        
        return r2


class TensorFlowTrainer(BaseTrainer):
    """TensorFlow训练器"""
    
    def train(self, data_path: str, params: dict = None):
        """训练TensorFlow模型"""
        # 加载和预处理数据
        X_train, X_test, y_train, y_test = self.load_and_preprocess_data(data_path)
        
        # 使用默认参数或用户提供的参数
        if params is None:
            params = ml_config.TENSORFLOW_PARAMS
        
        # 创建模型
        self.model = Sequential()
        
        # 添加输入层和隐藏层
        for units in params['hidden_layers']:
            self.model.add(Dense(units, activation='relu'))
            self.model.add(Dropout(params['dropout_rate']))
        
        # 添加输出层
        self.model.add(Dense(1))
        
        # 编译模型
        self.model.compile(optimizer='adam', loss='mean_squared_error')
        
        # 训练模型
        self.model.fit(
            X_train, y_train,
            batch_size=params['batch_size'],
            epochs=params['epochs'],
            validation_data=(X_test, y_test),
            verbose=1
        )
        
        # 评估模型
        score = self.evaluate(X_test, y_test)
        print(f"TensorFlow Model Score: {score}")
        
        return self.model
    
    def evaluate(self, X_test, y_test):
        """评估TensorFlow模型"""
        from sklearn.metrics import r2_score
        
        y_pred = self.model.predict(X_test).flatten()
        r2 = r2_score(y_test, y_pred)
        
        print(f"R2 Score: {r2}")
        
        return r2
