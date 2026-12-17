[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/push-as-service-self)

[]()[]()  
# 自助测试和自助分析
 

[]()[]()
#### 自助测试

自助测试支持开发者模拟服务器推送基于账号的订阅消息，并且生成请求参数报文用于开发者构造发送请求使用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/trbTXSAmRkOwHGNBOdjnog/note_3.0-zh-cn.png) 

每个元服务每日至多可推送1000条测试通知，次日刷新可推送次数；包括元服务未上架前调用接口发送的通知以及在自助测试可视化界面发送成功的测试消息。
 

 
 

- 登录AGC平台，点击"服务通知"菜单入口，进入“自助测试”页，点击“添加通知测试”按钮。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/x-gjUFnBTouKwfMTTBtdWA/zh-cn_image_0000002507978524.png)
 



- 进入通知测试详情页，输入正确的模板ID，即可查询对应模板消息配置区。填写完对应的信息，点击“发送通知”按钮，即可将消息下发至对应接收用户设备上。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/kfvap8kIQK-LFM5fQ0w98Q/zh-cn_image_0000002539818787.png)
 



- 点击“生成报文”按钮，弹出报文内容弹窗，点击“复制”按钮，可全文复制。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/clNWYtXuQiuZ__GQ5opOiA/zh-cn_image_0000002539939141.png)
 

- 基础配置

- 接收用户openId：接收测试通知消息的用户的openId

- 模板ID：成功选用模板对应的模板ID

- 模板标题 ：选用模板对应的模板标题，自动关联模板ID显示

 

- 消息配置

- 模板副标题：开发者在选用模板时配置的副标题

- 参数信息：包括参数名，参数类型以及具体值，支持根据格式要求修改不同参数值

 

 



- 点击“查看”按钮跳转至对应详情页，查看通知测试详情及测试结果。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ixzihQGJTUmnCeKo1xoZAg/zh-cn_image_0000002508139484.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/SpF5N-8xSWK8popg-N7_cw/zh-cn_image_0000002402706357.png)
 

 



- 如不需要测试记录，可点击“删除”按钮，删除对应的测试记录。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/MDwlGl5zSAGOdN8d1xj0RA/zh-cn_image_0000002539941867.png)
 



 
[]()[]()
#### 自助分析

自助分析可帮助开发者追踪某通知消息推送情况以及通知模板的用户订阅情况。
 
 
[]()[]()
#### [h2]消息追踪

登录AGC平台，点击"服务通知"菜单入口，进入“自助分析”页面。
 
输入三天内的有效requestId及正确的openId，点击“查询”按钮即可看到查询结果。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/JpDR9nlCSsq8ofwer5C95g/zh-cn_image_0000002539941981.png)
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/4JVfYWRPS7Ov4Yok10E3BA/zh-cn_image_0000002402866209.png)
 

 

 
 
[]()[]()
#### [h2]模板订阅状态轨迹

输入成功选用的模板ID和正确的openId，点击“查询“，即可看到指定模板在对应用户多个设备上的订阅状态。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/q3BDbHOsQj6OghepmLU5tw/zh-cn_image_0000002539822181.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/9Jo-G0_FQdSngiAXdGRydA/zh-cn_image_0000002402866221.png)
