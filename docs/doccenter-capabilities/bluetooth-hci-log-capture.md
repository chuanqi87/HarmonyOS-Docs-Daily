[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bluetooth-hci-log-capture)

[]()[]()  
# 如何抓取蓝牙HCI日志
 
 
[]()[]()
#### 简介

蓝牙/全场景开发者，可以通过开发者模式，一键采集蓝牙连接HCI日志，高效完成APP连接性能调试。该功能具有以下特点：
 

- 一键采集：操作简单，下拉通知栏点击开发者模式卡片，点击收集按钮即可完成HCI日志采集。

- 本地管理：抓取的HCI日志保存在文件管理可访问路径下，日志文件由手机用户管理。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/xQ8Vbpm3Q0OeiRaDxXvEwQ/note_3.0-zh-cn.png) 
 
蓝牙HCI日志抓取功能面向开发者提供便捷高效的蓝牙HCI日志抓取能力。
 
开发者抓取蓝牙HCI日志功能从API版本26.0.0开始支持，目前支持Phone、Tablet。
 
Release版本出于数据安全与隐私保护，会屏蔽HCI日志中蓝牙报文的payload数据，仅保留Header信息，因此若HCI日志报文数据解析不完整属正常现象。
  

 
  
[]()[]()
#### 操作步骤

  
[]()[]()
#### [h2]步骤一：开启开发者模式

在调测手机上进入开发者模式，开启方法请参考 [开启开发者选项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-developer-mode#section530763213432)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/HZHGAip8QluqLxho7SbMWQ/zh-cn_image_0000002843858147.png)
 
  
[]()[]()
#### [h2]步骤二：连接蓝牙设备进行调试

开启手机蓝牙，连接需要调试的蓝牙外设，进行设备连接调试或问题复现操作。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/qjB268eDTM6A8QjcSsOwnw/zh-cn_image_0000002843778167.png)
 
  
[]()[]()
#### [h2]步骤三：一键采集HCI日志

连接调试操作完毕后，下拉通知栏，点击开发者模式卡片，卡片下方会显示收集按钮，点击即可一键采集HCI日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/GzqrJgmxTSmaFq42NrGH2g/zh-cn_image_0000002815738376.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/pwGbW5ajTOWIgGeRitRr4A/zh-cn_image_0000002815578406.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/uK94SjcYTw-2Ed3UrnStHQ/note_3.0-zh-cn.png) 
 
点击"收集"后，系统开始采集HCI日志，采集过程约30秒，请耐心等待。
  
下拉通知栏的开发者模式卡片可以被移除，移除后将无法抓取HCI日志。若卡片已被移除，需在保证开发者模式开启的情况下，重启手机，卡片才可重新生效。请勿随意移除开发者模式卡片。
  

 
  
[]()[]()
#### [h2]步骤四：查看与导出HCI日志

采集完成后，进入手机文件管理，选择我的手机，点击Documents目录，即可找到日志压缩包
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/5SG2lsSnRLSZrk3fCznnkA/zh-cn_image_0000002843858149.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/l5S8QuPqQBS5UpiaaI9e6A/zh-cn_image_0000002843778169.png)
 
通过华为分享、三方应用等方式，将日志压缩包分享到PC侧。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/WyFAYPxvSlqeVazRo8lMQw/zh-cn_image_0000002815738378.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/fMUYTtV_R5yuTPjgihiZhw/note_3.0-zh-cn.png) 
 
抓取的HCI日志仅保存在手机本地，不自动上传，日志文件完全由手机用户管理。
  

 
  
[]()[]()
#### [h2]步骤五：在PC侧分析HCI日志

将日志压缩包从手机导出至PC后，使用蓝牙HCI日志分析工具（如Ellisys Bluetooth Analyzer、Wireshark等）打开日志文件进行分析。
