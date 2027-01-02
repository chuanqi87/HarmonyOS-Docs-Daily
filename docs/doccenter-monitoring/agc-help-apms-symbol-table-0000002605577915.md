[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-symbol-table-0000002605577915)

[]()[]()  
# 符号表
 

符号表是程序编译过程中生成的一种映射数据文件，其可用于将崩溃等问题的堆栈与日志还原为可读的源码。符号表页面提供符号表的查看、上传、下载与删除的管理能力。
 

- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，点击“应用管理”。

- 在左上角的应用列表中选择对应应用/元服务。

- 左侧导航栏选择“质量和运维 > APMS >配置管理”，进入配置管理主界面。

- 选择“符号表”页签，进入符号表管理页面。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/tpU6JvtlTmauV7tOkI-QVw/zh-cn_image_0000002836312647.png)
 
以下为符号表页面对应的筛选条件说明：
  


 | 
参数
   | 
说明
  
 
 | 
应用版本
   | 
应用的版本号
  
 
 | 
符号表文件
   | 
符号表文件名称
  
 
 | 
类型
   | 
符号表文件名称类型，包括：
 

- so：Native(C/C++)符号表文件

- map：ArkTS/JS符号表文件

- json：ArkTS/JS符号表文件

  
 
 | 
Build ID
   | 
Native(C/C++)符号表文件的构建产生唯一标识，可用于还原其对应构建产物二进制执行过程中产生的崩溃堆栈行。
  
 
 | 
大小
   | 
符号表文件的体积大小
  
 
 | 
上传时间
   | 
符号表文件的上传时间
  
  
 
 

- 点击操作栏的“下载”按钮可以下载指定符号表文件，点击“删除”按钮可以删除指定的符号表文件。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/wNuUhOMVQByz2byB3OjalA/zh-cn_image_0000002836192635.png)
 

 
[]()[]()
#### 符号表上传

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/4R52gjzaS8eedt8OyMCWCg/zh-cn_image_0000002808112642.png)
 

- 点击右上角的“点击上传”按钮，可以将符号表文件上传至后台，用于后续崩溃等故障问题分析的堆栈和日志的还原。

- 上传时需选择符号表所对应的应用版本。故障分析页面在还原堆栈时，将根据产生崩溃堆栈的应用版本，以及崩溃堆栈中的符号表文件名选择对应的符号表文件还原异常日志。

- 同时支持将相同版本的符号表文件打包成zip文件批量上传，但需确保所有so文件位于zip压缩包的根目录，且压缩后的zip文件小于3G。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/MI_AFzj-TMitHkhD43g90A/note_3.0-zh-cn.png) 

如果上传过相同文件名+应用版本的符号表文件，继续上传将会覆盖之前上传的文件。
 

 
 
[]()[]()
#### 符号表获取

方式：DevEco Studio构建生成
 
DevEco Studio是HarmonyOS应用的官方开发工具，当前在默认构建Release版本会默认生成app-symbol.zip文件，如下图所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/5uV9KwYJT6CcIl5D99d-jQ/zh-cn_image_0000002847191989.png)
 
请参考[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app#section106871996150)，通过IDE的“构建 > 上传产品”功能，上传应用.app包以及symbol目录下的app-symbol.zip文件；或者参考[符号表上传](#section186261531213)，通过页面直接上传app-symbol.zip的符号表文件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/kjLRSsStRJug6FTU7Lxk_g/zh-cn_image_0000002847112041.png)
