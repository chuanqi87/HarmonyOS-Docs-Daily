[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-stability-87)

[]()[]()  
# 如何获取应用打印的hilog日志到本地查看
 

[]()[]()
#### 问题现象

hilog日志如何导出到本地？
 
 
[]()[]()
#### 解决方案

hilog日志导出到本地有2种方案：
 

- hdc shell hilog > 导出的文件地址。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/HRQlY1CwTB6PHN6rypwKqw/zh-cn_image_0000002628554934.png)
 

- 通过hdc file recv /data/log/hilog获取。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/KRMZ3tjsSemabqJGj3X5jw/zh-cn_image_0000002628395034.png)
