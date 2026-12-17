[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-running-29)

[]()[]()  
# 设备管理点击“新建模拟器”按钮无响应
 

问题现象
 
点击New Emulator按钮无响应。
 
解决措施
 

- 打开本地计算机的设置，查找“可选功能”，然后选择“添加可选功能”。

- 搜索wmic，然后点击安装。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/2PlaYocFRQ2E0XHEj_uaTA/zh-cn_image_0000002654798127.png)
 

 



- 配置系统环境变量，以Win10为例，点击此电脑 > 属性 > 高级系统设置 > 高级 > 环境变量，在系统Path变量中添加%SystemRoot%\\System32\\Wbem。
