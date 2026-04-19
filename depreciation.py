class DepreciationCalculator:
    """固定资产折旧计算器类，实现四种常用折旧方法"""

    @staticmethod
    def straight_line(original_value, residual_value, useful_life):
        """
        直线法（平均年限法）计算折旧
        
        参数:
            original_value: 固定资产原值
            residual_value: 预计净残值
            useful_life: 预计使用年限（年）
        
        返回:
            每年折旧额的列表
        """
        if useful_life <= 0:
            raise ValueError("预计使用年限必须大于0")
        
        annual_depreciation = (original_value - residual_value) / useful_life
        depreciation_list = []
        current_value = original_value
        
        for year in range(1, useful_life + 1):
            depreciation = annual_depreciation
            accumulated_depreciation = annual_depreciation * year
            net_value = original_value - accumulated_depreciation
            
            depreciation_list.append({
                "year": year,
                "depreciation": round(depreciation, 2),
                "accumulated_depreciation": round(accumulated_depreciation, 2),
                "net_value": round(net_value, 2)
            })
            
            current_value = net_value
        
        return depreciation_list

    @staticmethod
    def double_declining_balance(original_value, residual_value, useful_life):
        """
        双倍余额递减法计算折旧
        
        参数:
            original_value: 固定资产原值
            residual_value: 预计净残值
            useful_life: 预计使用年限（年）
        
        返回:
            每年折旧额的列表
        """
        if useful_life <= 0:
            raise ValueError("预计使用年限必须大于0")
        
        depreciation_rate = 2 / useful_life
        depreciation_list = []
        current_value = original_value
        accumulated_depreciation = 0
        
        for year in range(1, useful_life + 1):
            if year <= useful_life - 2:
                depreciation = current_value * depreciation_rate
            else:
                depreciation = (current_value - residual_value) / 2
            
            accumulated_depreciation += depreciation
            net_value = original_value - accumulated_depreciation
            
            depreciation_list.append({
                "year": year,
                "depreciation": round(depreciation, 2),
                "accumulated_depreciation": round(accumulated_depreciation, 2),
                "net_value": round(net_value, 2)
            })
            
            current_value = net_value
        
        return depreciation_list

    @staticmethod
    def sum_of_years_digits(original_value, residual_value, useful_life):
        """
        年数总和法计算折旧
        
        参数:
            original_value: 固定资产原值
            residual_value: 预计净残值
            useful_life: 预计使用年限（年）
        
        返回:
            每年折旧额的列表
        """
        if useful_life <= 0:
            raise ValueError("预计使用年限必须大于0")
        
        depreciable_base = original_value - residual_value
        sum_of_years = useful_life * (useful_life + 1) / 2
        depreciation_list = []
        accumulated_depreciation = 0
        
        for year in range(1, useful_life + 1):
            remaining_life = useful_life - year + 1
            depreciation_rate = remaining_life / sum_of_years
            depreciation = depreciable_base * depreciation_rate
            accumulated_depreciation += depreciation
            net_value = original_value - accumulated_depreciation
            
            depreciation_list.append({
                "year": year,
                "depreciation": round(depreciation, 2),
                "accumulated_depreciation": round(accumulated_depreciation, 2),
                "net_value": round(net_value, 2)
            })
        
        return depreciation_list

    @staticmethod
    def units_of_production(original_value, residual_value, total_units, annual_units):
        """
        工作量法计算折旧
        
        参数:
            original_value: 固定资产原值
            residual_value: 预计净残值
            total_units: 预计总工作量
            annual_units: 每年工作量的列表
        
        返回:
            每年折旧额的列表
        """
        if total_units <= 0:
            raise ValueError("预计总工作量必须大于0")
        
        depreciable_base = original_value - residual_value
        depreciation_per_unit = depreciable_base / total_units
        depreciation_list = []
        accumulated_depreciation = 0
        total_used_units = 0
        
        for year, units in enumerate(annual_units, 1):
            if total_used_units + units > total_units:
                units = total_units - total_used_units
                if units <= 0:
                    break
            
            depreciation = units * depreciation_per_unit
            accumulated_depreciation += depreciation
            net_value = original_value - accumulated_depreciation
            total_used_units += units
            
            depreciation_list.append({
                "year": year,
                "units": units,
                "depreciation": round(depreciation, 2),
                "accumulated_depreciation": round(accumulated_depreciation, 2),
                "net_value": round(net_value, 2)
            })
            
            if total_used_units >= total_units:
                break
        
        return depreciation_list
