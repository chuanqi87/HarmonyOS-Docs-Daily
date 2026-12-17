[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-63)

[]()[]()  
# 2in1设备attach调试失败和增量调试失败
 

问题现象
 
1、2in1设备应用调试失败，报错信息如下图所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/5pNhxEOXSYeEyRCq_yFvhw/zh-cn_image_0000002654838125.png)
 
2、2in1设备应用使用增量调试失败，报错信息如下图所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/20Njy9EHTcqqKe9uygo4Jg/zh-cn_image_0000002624478808.png)
 
解决措施
 
2in1设备报上述错误可能原因是应用开启了应用加速服务功能，请在设备的设置 > 应用加速服务中，查看应用是否开启了应用加速服务，并关闭应用的加速服务。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/50NYNpwiRoyy-C8ky7nHKg/zh-cn_image_0000002654798173.png)
