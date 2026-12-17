[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-log-postback)

[]()[]()  
# 日志收集和诊断数据
 

若开发过程中遇到DevEco Studio卡顿、卡死或其他故障时，可通过如下两种方式回传日志信息，帮助DevEco Studio提升稳定性体验。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/UFA1OgM7Tn6agU24z1ZkGA/note_3.0-zh-cn.png) 

该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。
 

 
方式一
 
可点击DevEco Studio Error问题弹窗中的Send Report，点击OK后向DevEco Studio回传日志信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/ibNwdziUTriuW8-sJbMzOA/zh-cn_image_0000002779407318.png)
 

 
方式二
 

- 开发者需要开启数据采集功能，请在File > Settings（macOS为DevEco Studio > Preferences/Settings）> Appearance & Behavior > System Settings > Data Sharing设置界面，勾选Send usage statistics。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/S0IOe-ovQy6npN6fJNqHag/zh-cn_image_0000002779407320.png)
 

- 
回传DevEco Studio日志信息。
 

- 26.0.0及以上版本

- 点击菜单栏Help > Collect Logs and Diagnostic Data或点击工具窗口右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/Jzl7NvNIRXeZue-toRDxVg/zh-cn_image_0000002779567300.png)Feedback按钮。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/emi1gqrUSySWnjaKDJs8wA/zh-cn_image_0000002779567298.png)
 

- 在Problem Description中填写问题描述，点击Add可上传图片或视频文件，点击View Details查看和选择要上传的.log文件。若需上传日志文件，请勾选Upload DevEco Studio Logs。点击Submit，向DevEco Studio回传日志信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/OeReCoLdTAqNuW7jdV3sig/zh-cn_image_0000002808886963.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/fJVsfk5GQ0a61aLdPzxm1A/note_3.0-zh-cn.png) 

附件和日志文件最大支持上传500MB的文件，且附件仅支持上传图片或视频文件。
 

 

 

- 26.0.0以下版本

- 点击菜单栏Help > Collect Logs and Diagnostic Data。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/0uvQzCxMRsyiGmbnhuZq-Q/zh-cn_image_0000002808886965.png)
 

- 选择.log文件后，点击OK向DevEco Studio回传日志信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/m4kespzQQrGul-hgBKUwcw/zh-cn_image_0000002808766883.png)
