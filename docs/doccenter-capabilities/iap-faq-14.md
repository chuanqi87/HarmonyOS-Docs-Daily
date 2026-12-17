[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-faq-14)

[]()[]()  
# 如何解决证书链不完整？
 

如果开发者提供的证书在IAP服务内置信任库中查询不到，则该证书不被IAP信任，需要构造完整的信任链以被IAP信任。
 
此处以Chrome浏览器最新版本（一般是支持自动验证证书链）为工具，以华为的证书为例，手工构造完整的证书链步骤如下：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/AoR7-bU5R4yZPwaiVOLwJg/note_3.0-zh-cn.png) 
 
开发者也可以选择其他证书链工具构造完整的证书链。
  

 

- 
查看服务器证书。
  
访问[华为开发者网站](https://developer.huawei.com/consumer/cn/)，依次点击“查看网站信息 > 显示连接详情 > 显示证书 > 详细信息”，可查看证书状况，如下图所示：
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/kMLru72ISK2Ej3QU6EpCHg/zh-cn_image_0000002806146386.png)
  

- 
导出服务器证书链至文件中。
  
依次点击“服务器证书 > 导出 > Base64 编码 ASCII，证书链（*.pem;*.crt） > 保存”，如下图所示：
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/f3E0dnxFTmq7yo6sTTSFNg/zh-cn_image_0000002834386145.png)
  

- 
导出的证书链文件，使用文本编辑器打开.crt文件，可以看到与下图格式相似的PEM格式的证书内容，从上到下依次为“服务器证书 > 中间证书 > 根证书”，将已经拼接好的证书链返回给IAP服务器。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/e2dI9lR5S3mY8FbTe7cH2Q/zh-cn_image_0000002805986458.png)
