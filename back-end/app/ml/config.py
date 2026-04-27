from pydantic_settings import BaseSettings


class MLConfig(BaseSettings):
    """机器学习配置类"""
    # 模型配置
    MODEL_TYPES = ["XGBoost", "LightGBM", "TensorFlow"]
    DEFAULT_MODEL_TYPE = "XGBoost"
    
    # 训练配置
    RANDOM_STATE = 42
    TEST_SIZE = 0.2
    VALIDATION_SIZE = 0.2
    
    # XGBoost默认参数
    XGBOOST_PARAMS = {
        "n_estimators": 100,
        "max_depth": 6,
        "learning_rate": 0.1,
        "subsample": 0.8,
        "colsample_bytree": 0.8
    }
    
    # LightGBM默认参数
    LIGHTGBM_PARAMS = {
        "n_estimators": 100,
        "max_depth": 6,
        "learning_rate": 0.1,
        "subsample": 0.8,
        "colsample_bytree": 0.8
    }
    
    # TensorFlow默认参数
    TENSORFLOW_PARAMS = {
        "hidden_layers": [64, 32],
        "dropout_rate": 0.2,
        "batch_size": 32,
        "epochs": 100
    }
    
    # 特征工程配置
    FEATURES = [
        "year", "month", "day", "hour", "weekday",
        "is_weekend", "is_holiday", "season"
    ]
    TARGET = "power_value"
    
    # 数据预处理配置
    NUMERICAL_FEATURES = ["hour", "weekday"]
    CATEGORICAL_FEATURES = ["month", "season", "is_weekend", "is_holiday"]
    
    class Config:
        case_sensitive = True


ml_config = MLConfig()
