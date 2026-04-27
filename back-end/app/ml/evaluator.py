import pandas as pd
import numpy as np
from sklearn.metrics import (
    r2_score, mean_absolute_error, mean_squared_error,
    mean_absolute_percentage_error
)
import matplotlib.pyplot as plt
import seaborn as sns
import os


class Evaluator:
    """模型评估类"""
    
    @staticmethod
    def evaluate(y_true, y_pred):
        """评估模型性能"""
        metrics = {
            "r2": r2_score(y_true, y_pred),
            "mae": mean_absolute_error(y_true, y_pred),
            "mse": mean_squared_error(y_true, y_pred),
            "rmse": np.sqrt(mean_squared_error(y_true, y_pred)),
            "mape": mean_absolute_percentage_error(y_true, y_pred)
        }
        
        return metrics
    
    @staticmethod
    def plot_predictions(y_true, y_pred, save_path=None):
        """绘制预测值与真实值的对比图"""
        plt.figure(figsize=(10, 6))
        plt.scatter(y_true, y_pred, alpha=0.5)
        plt.plot([y_true.min(), y_true.max()], [y_true.min(), y_true.max()], 'r--', lw=2)
        plt.xlabel('True Values')
        plt.ylabel('Predicted Values')
        plt.title('True vs Predicted Values')
        plt.grid(True)
        
        if save_path:
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            plt.savefig(save_path)
        else:
            plt.show()
        
        plt.close()
    
    @staticmethod
    def plot_residuals(y_true, y_pred, save_path=None):
        """绘制残差图"""
        residuals = y_true - y_pred
        
        plt.figure(figsize=(10, 6))
        plt.scatter(y_pred, residuals, alpha=0.5)
        plt.axhline(y=0, color='r', linestyle='--')
        plt.xlabel('Predicted Values')
        plt.ylabel('Residuals')
        plt.title('Residual Plot')
        plt.grid(True)
        
        if save_path:
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            plt.savefig(save_path)
        else:
            plt.show()
        
        plt.close()
    
    @staticmethod
    def plot_feature_importance(model, features, save_path=None):
        """绘制特征重要性图"""
        if hasattr(model, 'feature_importances_'):
            importances = model.feature_importances_
            indices = np.argsort(importances)[::-1]
            
            plt.figure(figsize=(12, 6))
            plt.title('Feature Importances')
            plt.bar(range(len(features)), importances[indices], align='center')
            plt.xticks(range(len(features)), [features[i] for i in indices], rotation=45)
            plt.tight_layout()
            
            if save_path:
                os.makedirs(os.path.dirname(save_path), exist_ok=True)
                plt.savefig(save_path)
            else:
                plt.show()
            
            plt.close()
        else:
            print("Model does not have feature_importances_ attribute")
    
    @staticmethod
    def generate_evaluation_report(y_true, y_pred, features=None, model=None, save_dir=None):
        """生成完整的评估报告"""
        # 计算评估指标
        metrics = Evaluator.evaluate(y_true, y_pred)
        
        # 打印评估指标
        print("Evaluation Metrics:")
        for metric, value in metrics.items():
            print(f"{metric.upper()}: {value:.4f}")
        
        # 绘制图表
        if save_dir:
            os.makedirs(save_dir, exist_ok=True)
            
            # 预测值与真实值对比图
            Evaluator.plot_predictions(
                y_true, y_pred, 
                save_path=os.path.join(save_dir, 'predictions.png')
            )
            
            # 残差图
            Evaluator.plot_residuals(
                y_true, y_pred, 
                save_path=os.path.join(save_dir, 'residuals.png')
            )
            
            # 特征重要性图
            if model and features:
                Evaluator.plot_feature_importance(
                    model, features, 
                    save_path=os.path.join(save_dir, 'feature_importance.png')
                )
        
        return metrics
