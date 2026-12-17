[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-deployfunc)

[]()[]()  
# 部署函数
 

完成函数代码开发后，您可将函数部署到HarmonyOS 开发者中心，支持单个部署和批量部署。
 
单个部署仅部署选中的函数，批量部署则会将整个“cloudfunctions”目录下的所有函数同时部署到HarmonyOS 开发者中心。
 
下文以部署单个函数“my-cloud-function”为例，介绍如何部署函数。
 

- 右击“my-cloud-function”函数目录，选择“Deploy 'my-cloud-function'”。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/68RVsE7PQjyqBADdBCn4cA/note_3.0-zh-cn.png) 

如需批量部署多个函数，右击“cloudfunctions”目录，选择“Deploy Cloud Functions”即可部署该目录下所有函数。如“cloudfunctions”目录下同时存在云函数和云对象，云函数和云对象将会被一起部署到HarmonyOS 开发者中心。
 

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/1Wolv2EyQmemYIOTfVSNxg/zh-cn_image_0000002179498368.png)
 

- 您可在底部状态栏右侧查看函数打包与部署进度。
请您耐心等待，直至出现“Deploy successfully”消息，表示当前函数已成功部署。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/pkVZcVJHRU6uDRDXufVXIw/zh-cn_image_0000002179498360.png)
 

- 在菜单栏选择“Tools > CloudDev”。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/5toXyj-9Q0ycN0Nsqs5cTg/zh-cn_image_0000002214858997.png)
 

- 在打开的CloudDev面板中，点击“Serverless > Cloud Functions”下的“Go to console”，进入当前项目的云函数服务页面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/k__TaQVlQqyn7dMg988w_g/zh-cn_image_0000002214704617.png)
 

- 查看到“my-cloud-function”函数已成功部署至HarmonyOS 开发者中心，函数名称与本地工程的函数目录名相同。
部署成功后，您便可以从端侧调用云函数了，具体请参见[在端侧调用云函数](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-invokecloudfunc)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/KXTY602YSzShlN7fPxYkEg/zh-cn_image_0000002179338680.png)
