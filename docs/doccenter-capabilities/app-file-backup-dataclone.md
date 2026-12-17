[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-file-backup-dataclone)

[]()[]()  
# 应用数据备份恢复验证指导
 

为方便开发者验证[应用接入数据备份恢复](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-file-backup-extension)结果，此篇指南介绍了在鸿蒙设备上通过数据克隆应用触发数据备份恢复，以及常见问题说明。
  
[]()[]()
#### 环境准备


- 调试设备：两部鸿蒙设备，系统版本在HarmonyOS 6.0.0.115及以上，数据克隆版本在6.0.0.516及以上。

- 安装应用：两部设备都要安装待测试应用。

 
  
[]()[]()
#### 触发数据备份恢复


- 
打开数据克隆应用，一部设备选择“这是新设备”，作为数据恢复侧，另一部设备选择“这是旧设备”，作为数据备份侧，按照提示连接两部设备。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/Pfggi6xGRXCoZyU3d9L2dw/zh-cn_image_0000002805985582.png)
  

- 
在选择数据页面，点击应用及数据，勾选待测试应用。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/0dwqpP54Tt6RK_kDQpmTVg/zh-cn_image_0000002834465265.png)
  

- 
等待备份恢复完成，根据备份恢复结果，并结合日志分析备份和恢复流程是否正常。
  

 
  
[]()[]()
#### 常见问题说明

  
[]()[]()
#### [h2]在“应用及数据”页面没有找到待测试应用

问题现象
 
在“应用及数据”页面勾选应用时，找不到待测试应用。
 
可能原因
 
备份侧设备没有安装待测试应用。
 
解决措施
 
在备份侧设备安装待测试应用。
 
  
[]()[]()
#### [h2]迁移结果显示“仅克隆应用，不迁移数据”

问题现象
 
克隆结束后，迁移结果显示“仅克隆应用，不迁移数据”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/uZypI_kKROq2tbrJUkG1OA/zh-cn_image_0000002806145516.png)
 
可能原因
 
onBackup/onBackupEx未按照规范实现。
 
解决措施
 
请排查是否符合[应用接入数据备份恢复](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-file-backup-extension)规范，并结合日志分析onBackup/onBackupEx执行流程。
 
  
[]()[]()
#### [h2]迁移结果显示“应用数据恢复失败”

问题现象
 
克隆结束后，迁移结果显示“应用数据恢复失败”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/LjX34oj2RqiNPpKIPCvxtw/zh-cn_image_0000002834385273.png)
 
可能原因
 

- 
恢复侧设备未安装待测试应用。
  

- 
onRestore/onRestoreEx未按照规范实现。
  

 
解决措施
 

- 
在恢复侧设备安装待测试应用。
  

- 
请排查是否符合[应用接入数据备份恢复](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-file-backup-extension)规范，并结合日志分析onRestore/onRestoreEx执行流程。
