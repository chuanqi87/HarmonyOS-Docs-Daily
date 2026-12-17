[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/developer_information-0000002633581712)

[]()[]()  
# 配置开发者信息
 

如商家涉及开发接入场景（接收关注关系通知、发送模板消息、发布文章等），您需进入管理界面，配置开发者信息。
 
1、新建服务号项目。
 
登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/#/home/)，选择“开发者管理”，进入菜单“ID、证书和Profile”，点击APP ID页面后选择“项目管理”，首次使用不存在项目ID时，需要给服务号创建一个项目，创建成功后可在页面上面获取到项目ID（调用开放能力API时需要用到）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/P5D0yNl-RCm6jcCpSShyAg/zh-cn_image_0000002793713035.png)
 

 
2.新建服务号凭证
 
进入[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/myProject) -"开发者管理"-“ID、证书和Profile”-“凭证”，选择项目级凭证，新建一个凭证。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/q5Ba3r30TjiVxG8d0Ir6lg/zh-cn_image_0000002793712327.png)
 
选择“服务账号凭证”，创建一个用于服务号开放能力的凭证。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/WDbVgfCpSICILO-qtKDQwA/zh-cn_image_0000002764485492.png)
 
输入信息确认后，提示已生成的信息，Json配置文件通过浏览器自动下载保存到计算机本地，请妥善保管配置文件中凭证，请勿随意发给未授权的第三方。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/6KmSfIMXTNiICtO6Sxdm-A/zh-cn_image_0000002793794177.png)
 
3.设置服务号与项目和凭证的关联
 
返回商家服务号列表页，进入目标服务号管理页面“装修与设置“-“设置开发者信息”，选择“项目名称”和“凭证ID”，保存成功后，完成服务号与项目、凭证的关联。
 
需要关注关系通知，需要打开开关，开关关闭则平台不会发送关注关系通知。
 
服务号消息回调通知用于模板消息发送后，用户阅读结果的回执通知。开关关闭则不会发送通知给开发者。
 
填写回调接口配置的相关信息，完成后点击“提交”即可成功配置开发者信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/XC3y55l8QKeYeUbi-QS_wA/zh-cn_image_0000002716263577.png)
