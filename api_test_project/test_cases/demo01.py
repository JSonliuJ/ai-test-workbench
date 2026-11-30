import requests
import jsonpath
#session-cookie机制用requests.Session(发请求自动记录cookie后面直接直接用
#token机制可以用session，没有效果需要手动传token一旦遇到seession机制认证的，什么都不用处理，直接发请求
# requests.request发请求每次都是全新的会话，不会记录之前的请求
# 登录接口
url1='http://shop-xo.hctestedu.com/index.php?s=/api/user/login&application=app&application_client_type=weixin'
data={"accounts":"youyi","pwd":"123456","type":"username"}
res=requests.post(url=url1,data=data)
print(res.json())
# token=res.json()['data']['token']
token = jsonpath.jsonpath(res.json(),'$..data..token')[0]
print("token:",token)
# 加入购物车
url2='http://shop-xo.hctestedu.com/index.php?s=api/cart/save&application=app&application_client_type=weixin&token='+token
data2={"goods_id":"2","stock":"3"}
res2=requests.post(url=url2,json=data2)
print(res2.json())
