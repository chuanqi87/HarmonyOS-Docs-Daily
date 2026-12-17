[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-add-credential-0000002415343501)

[]()[]()  
# 注册模拟器调试凭据
 

应用/元服务在模拟器中启动时，该模拟器下会生成调试凭据并输出到日志，您需要将生成的调试凭据注册到HarmonyOS 开发者中心，才可在模拟器中调试应用/元服务。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/FsDb88LwQtefM1pTYQ5h6g/note_3.0-zh-cn.png) 


- 一个团队账号下最多允许注册100个调试凭据。

- 一个应用/元服务可以注册多个调试凭据，但一个调试凭据仅能绑定一个应用/元服务。

 

 
[]()[]()
#### 前提条件


- 您已在HarmonyOS 开发者中心为应用/元服务创建APP ID，具体操作请分别参见[为HarmonyOS应用创建APP ID](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506#section16423184171915) | [为元服务创建APP ID](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-atomic-service-0000002247795706#section16423184171915)。

- 您已获取应用/元服务在模拟器中启动时日志中打印的调试凭据。例如，获取Cloud Foundation Kit调试凭据可参考[使用模拟器调试](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-emulator)。

 
 
[]()[]()
#### 操作步骤


- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入“开发者管理”页面。

- 左侧导航栏选择“ID、证书和Profile > 模拟器调试凭据”，进入“模拟器调试凭据”页面，点击右上角“注册凭据”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/JeaLecX-TN26SVJswAHqBQ/zh-cn_image_0000002727464732.png)
 

 

- 在“注册凭据”页面，填写凭据信息后，点击“注册”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/mh5J3HIZTiy1uLKvGmFlww/zh-cn_image_0000002718929930.png)
 

  


 | 
参数
   | 
说明
  
  
 | 
应用名称
   | 
选择需注册调试凭据的应用/元服务名称。
 
 注意： 

请确保此处选择的是模拟器中生成调试凭据的应用/元服务。如选择错误，注册的调试凭据将不可用。需先删除调试凭据，再重新绑定正确的应用/元服务。
 

  
 
 | 
包名
   | 
选择应用名称后自动填充。
  
 
 | 
调试凭据
   | 
输入已获取的模拟器调试凭据。
  
 
 | 
备注
   | 
填写备注信息，如自定义的凭据名称等。不超过100字。
  
  
 
 

- 调试凭据注册成功，“模拟器调试凭据”页面展示凭据信息。

- 点击“编辑”，可修改凭据备注。

- 点击“删除”，可删除凭据。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/07cX7qw4QAqgGEkPTQxg0Q/caution_3.0-zh-cn.png) 

凭据删除后无法再用于模拟器中调试应用/元服务，请谨慎操作。
 

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/U9ecEEfpQROFIvhNdb2NeA/zh-cn_image_0000002727624902.png)
