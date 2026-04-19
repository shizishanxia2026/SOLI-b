from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from depreciation import DepreciationCalculator

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """主页路由，显示折旧计算器表单"""
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    """计算折旧的API路由"""
    try:
        # 获取表单数据
        data = request.get_json()
        
        # 通用参数
        original_value = float(data.get('original_value', 0))
        residual_value = float(data.get('residual_value', 0))
        depreciation_method = data.get('method', 'straight_line')
        
        # 验证通用参数
        if original_value <= 0:
            return jsonify({'error': '固定资产原值必须大于0'}), 400
        
        if residual_value < 0:
            return jsonify({'error': '预计净残值不能为负数'}), 400
        
        if residual_value >= original_value:
            return jsonify({'error': '预计净残值必须小于固定资产原值'}), 400
        
        # 根据折旧方法计算
        if depreciation_method == 'straight_line':
            # 直线法
            useful_life = int(data.get('useful_life', 0))
            if useful_life <= 0:
                return jsonify({'error': '预计使用年限必须大于0'}), 400
            
            result = DepreciationCalculator.straight_line(
                original_value, residual_value, useful_life
            )
            method_name = '直线法（平均年限法）'
            
        elif depreciation_method == 'double_declining':
            # 双倍余额递减法
            useful_life = int(data.get('useful_life', 0))
            if useful_life <= 0:
                return jsonify({'error': '预计使用年限必须大于0'}), 400
            
            result = DepreciationCalculator.double_declining_balance(
                original_value, residual_value, useful_life
            )
            method_name = '双倍余额递减法'
            
        elif depreciation_method == 'sum_of_years':
            # 年数总和法
            useful_life = int(data.get('useful_life', 0))
            if useful_life <= 0:
                return jsonify({'error': '预计使用年限必须大于0'}), 400
            
            result = DepreciationCalculator.sum_of_years_digits(
                original_value, residual_value, useful_life
            )
            method_name = '年数总和法'
            
        elif depreciation_method == 'units_of_production':
            # 工作量法
            total_units = float(data.get('total_units', 0))
            annual_units_str = data.get('annual_units', '')
            
            if total_units <= 0:
                return jsonify({'error': '预计总工作量必须大于0'}), 400
            
            # 解析每年工作量
            try:
                annual_units = [float(x.strip()) for x in annual_units_str.split(',') if x.strip()]
                if not annual_units:
                    raise ValueError("未提供每年工作量")
            except ValueError as e:
                return jsonify({'error': f'每年工作量格式错误: {e}'}), 400
            
            result = DepreciationCalculator.units_of_production(
                original_value, residual_value, total_units, annual_units
            )
            method_name = '工作量法'
            
        else:
            return jsonify({'error': '未知的折旧方法'}), 400
        
        # 计算汇总信息
        total_depreciation = sum(item['depreciation'] for item in result)
        
        return jsonify({
            'success': True,
            'method_name': method_name,
            'original_value': original_value,
            'residual_value': residual_value,
            'total_depreciation': round(total_depreciation, 2),
            'years': len(result),
            'result': result
        })
        
    except ValueError as e:
        return jsonify({'error': f'输入数据格式错误: {e}'}), 400
    except Exception as e:
        return jsonify({'error': f'计算过程中发生错误: {e}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
