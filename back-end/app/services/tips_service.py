from typing import List, Dict
from datetime import datetime


class TipsService:
    """节能建议服务类"""
    
    @staticmethod
    def get_energy_saving_tips(
        consumption: float,
        season: int,
        time_of_day: int
    ) -> List[str]:
        """获取节能建议"""
        tips = []
        
        # 根据能耗水平给出建议
        if consumption > 10:
            tips.append("您的能耗较高，建议检查是否有电器待机耗电")
            tips.append("建议使用节能模式的电器")
        elif consumption > 5:
            tips.append("能耗适中，建议继续保持良好的用电习惯")
        else:
            tips.append("能耗较低，继续保持节能好习惯！")
        
        # 根据季节给出建议
        if season == 0:  # 春季
            tips.append("春季温度适宜，建议多开窗通风，减少空调使用")
        elif season == 1:  # 夏季
            tips.append("夏季使用空调时，建议温度设置在26℃左右")
            tips.append("建议使用遮阳帘，减少室内温度升高")
        elif season == 2:  # 秋季
            tips.append("秋季温度适宜，建议多开窗通风，减少空调使用")
        else:  # 冬季
            tips.append("冬季使用暖气时，建议温度设置在18-20℃")
            tips.append("建议检查门窗密封性，减少热量散失")
        
        # 根据一天中的时间给出建议
        if time_of_day >= 18 or time_of_day <= 6:  # 晚上和凌晨
            tips.append("建议关闭不必要的灯光和电器")
        elif time_of_day >= 12 and time_of_day <= 14:  # 中午
            tips.append("建议拉上窗帘，减少室内温度升高")
        
        return tips
    
    @staticmethod
    def get_appliance_specific_tips(appliance_type: str) -> List[str]:
        """获取特定电器的节能建议"""
        tips_map = {
            "air conditioner": [
                "定期清洁空调滤网，提高制冷效率",
                "使用空调时关闭门窗，减少冷气流失",
                "温度设置在26℃左右，每调高1℃可节约6%的能耗"
            ],
            "refrigerator": [
                "冰箱不要放置在阳光直射的地方",
                "定期除霜，保持制冷效率",
                "尽量减少开门次数和时间"
            ],
            "washing machine": [
                "使用冷水洗涤，可节约90%的能耗",
                "满载洗涤，避免半载运行",
                "选择合适的洗涤程序"
            ],
            "water heater": [
                "温度设置在45-50℃之间",
                "使用保温罩，减少热量散失",
                "洗澡前15-30分钟再开启热水器"
            ],
            "lighting": [
                "更换为LED灯泡，节能80%以上",
                "养成随手关灯的习惯",
                "使用自然光，白天尽量不开灯"
            ]
        }
        
        return tips_map.get(appliance_type.lower(), ["建议定期检查电器能耗，及时更换高能耗设备"])
    
    @staticmethod
    def get_customized_tips(user_consumption_pattern: Dict) -> List[str]:
        """根据用户的能耗模式给出个性化建议"""
        tips = []
        
        # 分析用户的能耗模式
        if "high_consumption_times" in user_consumption_pattern:
            high_times = user_consumption_pattern["high_consumption_times"]
            tips.append(f"您在{high_times}时段能耗较高，建议调整用电时间")
        
        if "high_consumption_appliances" in user_consumption_pattern:
            appliances = user_consumption_pattern["high_consumption_appliances"]
            for appliance in appliances:
                tips.extend(TipsService.get_appliance_specific_tips(appliance))
        
        return tips
