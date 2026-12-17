[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-faq-1)

[]()[]()  
# 1001500001 应用指纹证书校验失败的可能原因和解决办法
 

问题现象
 
调用接口报错1001500001 应用指纹证书校验失败。
 
可能原因
 

- 
client_id配置错误（例如：错配成项目的Client ID）。
  

- 
应用的指纹证书未配置或配置错误。
  

- 
更换证书后未重新配置证书指纹。
  

- 
指纹证书添加完成后，公钥指纹仍未生效。
  

- 
安装调试证书签名包后再安装相同版本的发布证书签名包，或安装发布证书签名包后再安装相同版本的调试证书签名包。
  

- 
应用运行的HarmonyOS系统版本为HarmonyOS 6.0.0(20)以下时，使用自动签名方式配置签名，未使用手动签名。
  

- 
模拟器中使用发布证书签名包调用接口。
  

 
解决措施
 

- 
检查module type为entry的模块下的module.json5配置文件中的Client ID是否正确，请参考[配置Client ID](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-client-id)。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/ZhS8tegiRU2vV7f-zyt5Sg/zh-cn_image_0000002792877868.png)
  

- 
检查AppGallery Connect上是否正确配置应用的指纹证书，详情请见[添加公钥指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cert-fingerprint-0000002278002933#section7398154810570)。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/lbaI14J0QGC0tvJTbvAFfA/zh-cn_image_0000002821757755.png)
  

- 
证书更换后，重新配置更换后的证书指纹。
  

- 
配置公钥指纹10分钟后，您可通过修改应用工程 > app.json5中的versionCode触发公钥指纹生效。具体修改方法见下图所示。
  

- 
调试证书切换为发布证书或发布证书切换为调试证书，需要升级应用的版本号（修改应用工程 > app.json5中的versionCode），具体修改方法见下图所示。
 
图1 修改前
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/cB1PCj9KQSmjONasBZatQQ/zh-cn_image_0000002821757753.png)
  
图2 修改后
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/p6PvGjJNQXCFOGEQR9XEJw/zh-cn_image_0000002793037816.png)
  

- 
应用运行的HarmonyOS系统版本为HarmonyOS 6.0.0(20)以下时，请使用手动签名方式配置签名。详情请参考[配置签名和指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-sign-fingerprints)章节。
  

- 
模拟器中请使用调试证书签名包调用接口。
