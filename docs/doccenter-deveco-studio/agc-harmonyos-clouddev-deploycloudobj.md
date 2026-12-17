[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-deploycloudobj)

[]()[]()  
# 部署云对象
 

完成云对象代码开发后，您可将云对象部署到HarmonyOS 开发者中心，支持单个部署和批量部署。
 
单个部署仅部署选中的云对象，批量部署则会将整个“cloudfunctions”目录下的所有云对象同时部署到HarmonyOS 开发者中心。
 
下文以部署单个云对象“my-cloud-object”为例，介绍如何部署云对象。
 

- 右击“my-cloud-object”云对象目录，选择“Deploy 'my-cloud-object'”。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/1HSmncOoQoSZJzqDVVREBQ/note_3.0-zh-cn.png) 

如需批量部署多个云对象，右击“cloudfunctions”目录，选择“Deploy Cloud Functions”即可部署该目录下所有云对象。如“cloudfunctions”目录下同时存在云函数和云对象，云函数和云对象将会被一起部署到HarmonyOS 开发者中心。
 

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/2OPYB41SSPqRrM8_BK9t_Q/zh-cn_image_0000002179338528.png)
 

- 您可在底部状态栏右侧查看云对象打包与部署进度。
请您耐心等待，直至出现“Deploy successfully”消息，表示当前云对象已成功部署。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/hWdjLMYPQ9iWKtEv3Uyo2g/zh-cn_image_0000002214704473.png)
 

- 在菜单栏选择“Tools > CloudDev”。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/bvHrwbEbSUmWWC4Wr_plzg/zh-cn_image_0000002179498224.png)
 

- 在打开的CloudDev面板中，点击“Serverless > Cloud Functions”下的“Go to console”，进入当前项目的云函数服务页面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/56fBbNslSt22C7-iX2qWnQ/zh-cn_image_0000002214858857.png)
 

- 查看到“my-cloud-object”云对象已成功部署至HarmonyOS 开发者中心，云对象名称与本地工程的云对象目录名相同。
部署成功后，您便可以从端侧调用云对象了，具体请参见[在端侧调用云对象](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-invokecloudobj)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/7L-yikr6Sr-f3eaTLnQEWg/zh-cn_image_0000002179338540.png)
