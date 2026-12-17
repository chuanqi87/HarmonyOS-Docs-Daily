[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-log-postback)

[]()[]()  
# 日志收集和诊断数据
 

若开发过程中遇到DevEco Studio卡顿、卡死或其他故障时，可通过如下两种方式回传日志信息，帮助DevEco Studio提升稳定性体验。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/XjhukDFPSueiDGOPfbMtjQ/note_3.0-zh-cn.png) 

该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。
 

 
方式一
 
可点击DevEco Studio Error问题弹窗中的Send Report，点击OK后向DevEco Studio回传日志信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/cnakf8gCRn-fn1XHqsyB9Q/zh-cn_image_0000002793023576.png)
 

 
方式二
 

- 开发者需要开启数据采集功能，请在File > Settings（macOS为DevEco Studio > Preferences/Settings）> Appearance & Behavior > System Settings > Data Sharing设置界面，勾选Send usage statistics。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/1vJkkyZxTkesrBPet3taSQ/zh-cn_image_0000002821823521.png)
 

- 
回传DevEco Studio日志信息。
 

- 26.0.0及以上版本

- 点击菜单栏Help > Collect Logs and Diagnostic Data或点击工具窗口右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/3cbFtrBKR6qsarz2uzj3Fw/zh-cn_image_0000002792863598.png)Feedback按钮。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/FrPAMl7nTXqyq2CyEk53kg/zh-cn_image_0000002793023568.png)
 

- 在Problem Description中填写问题描述，点击Add可上传图片或视频文件，点击View Details查看和选择要上传的.log文件。若需上传日志文件，请勾选Upload DevEco Studio Logs。点击Submit，向DevEco Studio回传日志信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/SaByBuJNTjKMpfAMx7w06A/zh-cn_image_0000002792863612.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/pxUd_V2zQB6QkLHcjc92iA/note_3.0-zh-cn.png) 

附件和日志文件最大支持上传500MB的文件，且附件仅支持上传图片或视频文件。
 

 

 

- 26.0.0以下版本

- 点击菜单栏Help > Collect Logs and Diagnostic Data。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/mS_ATNf7SVCaomFl2wyXHg/zh-cn_image_0000002793023572.png)
 

- 选择.log文件后，点击OK向DevEco Studio回传日志信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/LSxk_V51S3-gAYMpdL9jbw/zh-cn_image_0000002792863602.png)
