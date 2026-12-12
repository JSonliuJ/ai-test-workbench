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
if __name__ == __main__:
    pytest_args=[
        '-s',
        '-v',
        '--capture=sys',
        '--clean-alluredir',
        '-alluredir=allure-results',
        'test_case' #运行用例'
        ]
    pytest.main(pytest_args)