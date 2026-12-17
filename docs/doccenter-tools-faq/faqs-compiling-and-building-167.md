[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-167)

[]()[]()  
# 编译报错“Duplicate 'Module-Abilities' object names detected.”
 

错误描述
 
Module-Abilities对象名称重复。
 
可能原因
 
依赖的HAR模块中module.json5的abilities数组中存在重复的ability对象名称。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/nfyP39WrT7WjT53LPAxyHg/zh-cn_image_0000002654837963.png)
 
解决措施
 
检查依赖的HAR模块在module.json5文件中的abilities字段，确保每个ability的name唯一。
