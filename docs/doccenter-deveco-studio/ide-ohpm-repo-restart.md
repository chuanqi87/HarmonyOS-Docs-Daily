[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-restart)

[]()[]()  
# ohpm-repo restart
 

重新启动ohpm-repo服务。
 
[]()[]()
#### 前提条件

已成功执行[install命令](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-install)，并按要求刷新环境变量。
 
 
[]()[]()
#### 命令格式

```screen
ohpm-repo restart 
```
 
 
[]()[]()
#### 功能描述

停止当前ohpm-repo服务，重新启动一个新的ohpm-repo服务。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/E2U3uFhxThWFZbi54D8m3Q/note_3.0-zh-cn.png) 

启动时将ohpm-repo服务的pid存放到<deploy_root>/runtime/.pid文件，其中<deploy_root>为[ohpm-repo私仓部署目录](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123)。
 

 
 
[]()[]()
#### 示例

执行以下命令：
 
```screen
ohpm-repo restart
```
 
结果示例：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/m44dDI4jShCzwXaxx14h8g/zh-cn_image_0000002779405398.png)
