[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-others-hot-reload)

[]()[]()  
# 启用热重载功能修改js/json文件不生效
 

问题现象：
 
修改js/json文件出现热重载功能不生效，日志报错：
 
```text
BundleResourceLoader --> request -> fetch bundle resource from ascfDevServer failed, name: undefined, message: It is not allowed to access this domain
```
 
可能原因：
 
设备没有开启“开发中元服务豁免管控”选项。
 
解决措施：
 
在[开发者选项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-developer-mode#section530763213432)中，开启“开发中元服务豁免管控”。
 
通过HiLog快速查看error日志方法：
 

- 
[]()[]()点击DevEco Studio底部的Log。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/AhERFKisQcyXX9M0vPZNlw/zh-cn_image_0000002807303222.png)
  

- 
[]()[]()在搜索栏搜索“fetch bundle resource from ascfDevServer failed, name”。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/eSemQcIHQP-d8jAAoHC38A/zh-cn_image_0000002835422953.png)
