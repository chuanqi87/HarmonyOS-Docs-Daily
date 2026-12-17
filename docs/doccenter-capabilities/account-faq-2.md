[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-faq-2)

[]()[]()  
# 1001502014 应用未申请scopes或permissions权限的可能原因和解决方法
 

问题现象
 
调用接口报错1001502014 应用未申请scopes或permissions权限。
 
可能原因
 

- 
没有申请对应的账号权限。
  

- 
权限申请成功后，最迟会在25小时后生效。
  

- 
使用[获取风险等级](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-get-risklevel-introduction)能力，但未申请获取风险等级权限。
  

 
解决措施
 

- 
申请对应权限，请见[申请账号权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-config-permissions)章节。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/IJqXJiJvQuqtzmp-DgY89g/zh-cn_image_0000002792877844.png)
  

- 
权限申请通过后，您可通过修改应用工程 > app.json5中的versionCode触发权限生效。
 
图1 修改前
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/kxmaFEkQQAOO5ZdvUv1Trg/zh-cn_image_0000002821757753.png)
  
图2 修改后
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/orH2M2M5QXOf1dY-j0JmQg/zh-cn_image_0000002793037816.png)
  

- 
确认是否需要使用获取风险等级能力，如需使用，请参考[获取风险等级](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-get-risklevel-introduction)申请对应权限。
