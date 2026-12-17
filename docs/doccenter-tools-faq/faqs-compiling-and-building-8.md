[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-8)

[]()[]()  
# 编译报错“Could not load ${file1} (imported by ${file2}): Maximum call stack size exceeded”
 

问题现象
 
Stage模板工程编译构建失败，提示 “ERROR: Could not load ${file1} (imported by ${file2}): Maximum call stack size exceeded”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/oThYfAIGT8mddlNkoGAFZg/zh-cn_image_0000002654797835.png)
 
解决措施
 
问题源于file1位于当前工程外，步骤如下：
 

- 在工程中右键选择New > Module...。

- 选择Static Library模板。

- 配置build-profile.json中的dependencies添加HAR引用。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/JA9r9w5iQN6Rkjfjp50Qbg/zh-cn_image_0000002624638380.png)
