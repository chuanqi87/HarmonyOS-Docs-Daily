[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-18)

[]()[]()  
# 如何查看应用是否为系统应用
 


- 连接设备。

- 执行以下命令打印日志（Bundle Name获取参考：[bundleManager.getBundleInfoForSelf](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself)）：
```powershell
hdc shell bm dump -n <Bundle Name>
```
 

- 当isSystemApp字段返回值为true时，表示当前应用是系统应用。
[]()[]()返回的部分结果如下图所示：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/A_3EzelQSHaojl7d7CWZFw/zh-cn_image_0000002624476468.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/QQ7C_hwmR8SXyQ8T1U3iag/zh-cn_image_0000002654795827.png)
