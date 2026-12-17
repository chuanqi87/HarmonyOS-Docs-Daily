[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-15)

[]()[]()  
# LABEL_VALUE_ERROR处理指导
 

问题现象
 
在工程同步、编译构建过程中，提示LABEL_VALUE_ERROR错误信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/emjPD_yvT0S4IpgQIfJtLw/zh-cn_image_0000002654797843.png)
 
解决措施
 
该问题由config.json文件的资源引用规则变更引起，需将“label”字段的取值修改为资源引用方式。
 

- 在resources > base > element中的string.json中添加对应的字符串信息。

- 在config.json中重新引用该字符串资源。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/AKKAoKhnRvSrYv5xcIeRVA/zh-cn_image_0000002624638388.png)
