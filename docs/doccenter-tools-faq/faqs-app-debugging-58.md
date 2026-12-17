[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-58)

[]()[]()  
# 如何保证代码修改后每次Run之后Preferences存储的用户信息不会被清除
 

如果需要在运行后保留存储在Preferences中的用户信息，可以在DevEco Studio中进行如下设置：点击“Run”->“Edit Configurations...”，进入“Debug Configurations”->“General”->“Installation Options”，勾选“Keep Application Data”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/8ZSgYmhXRg6MASZzTdzDGQ/zh-cn_image_0000002654798171.png)
