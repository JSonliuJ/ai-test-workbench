# -- encoding: utf-8 --
# @time:    	2026/12/12 下午8:18
# @Author: 		JsonLiu
# @Email:  		492224300@qq.com
import pytest
#统一运行文件，生成allure报告
#"-s','-v' 详细信息
#--capture=sys 小附件
# '--clean-alluredir'，每次的测试数据都是最新的
# --alluredir=测试数据文件夹名称（可以变化不建议变化）
# test_case执行用例目录
'''
@allure.epic > @allure.feature > @allure.story > @allure.title
1.@allure.epic("项目大版本/业务线")最高层级，例如：学生管理系统V1.0
2.@allure.feature("一级功能模块")：学生管理模块、账号用户模块
3.@allure.story("二级业务场景"）：学生增删改查、用户信息修改
4.@allure.title（"用例中文短标题"）：替代晦涩英文函数名，一眼看懂用例目的
5.@allure.description("详细用例说明")：前置条件、测试步骤、预期结果，展示在
报告详情页
6.@allure.severity(allure.severity_level.xxx)用例优先级critical核心 noramal正常 minor次要的流程
'''
if __name__ == '__main__':
    pytest_args=[
        '-s',
        '-v',
        '--capture=sys',
        '--clean-alluredir',
        '-allure=allure-results',
        'test_case' #运行用例'
        ]
    pytest.main(pytest_args)
